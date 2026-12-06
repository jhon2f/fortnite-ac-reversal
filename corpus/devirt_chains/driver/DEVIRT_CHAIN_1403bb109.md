# Devirtualized pseudocode — chain driver_1403bb109

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb109` |
| seed | `0xf9e4f5a187737bc9` |
| insns_emulated | `4000` |
| expected_insns | `1862` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd9f2506ef4466c1f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1764 |
| raw mem_writes | 5947 |
| stmts after lifting | 3691 |
| constant-only writes before fold | 2098 |
| constant-only writes after fold  | 2098 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1284 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x60d36fe4335381a5
   rcx = 0x73b70ad7f7460aa8
   rdx = 0xd9f2506ef4465c1d
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd9f2506ef4466c21
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2952)
    t3 = (v2975 * v2953)
    t4 = (v3094 - v2983)
    t5 = (v2983 + v2943)
    t6 = zext<?>(v3840)
    t7 = (v3721 * v3841)
    t8 = (v3554 + v3848)
    t9 = (v3865 - v3848)
   t10 = (v3841 | v4060)
   t11 = (v4306 | v4288)
   t12 = (v4320 * v4313)
   t13 = (v4340 - v4322)
   t14 = (v4358 + v4322)
   t15 = (v4366 + v4376)
   t16 = (v4430 * v4313)
   t17 = (v4438 - v4434)
   t18 = (v4454 + v4434)
   t19 = (v4462 + v4470)
   t20 = (v4541 * v4326)
   t21 = (v4553 - v4549)
   t22 = (v4569 + v4549)
   t23 = (v4577 + v4587)
   t24 = (v4633 * v4326)
   t25 = (v4650 - v4635)
   t26 = (v4677 + v4635)
   t27 = (v4685 + v4693)
   t28 = (v4745 * v4326)
   t29 = (v4751 - v4747)
   t30 = (v4767 + v4747)
   t31 = (v4775 + v4783)
   t32 = (v4829 - v4850)
   t33 = (v4860 - v4850)
   t34 = (v4883 + v4852)
   t35 = (v4891 * v4326)
   t36 = (v4883 + v4862)
   t37 = (v4897 - v4893)
   t38 = (v4874 + v4870)
   t39 = (v4913 + v4893)
   t40 = (v4921 + v4929)
   t41 = (v4965 + v4852)
   t42 = (v4983 * v4326)
   t43 = (v4965 + v4862)
   t44 = (v4991 - v4987)
   t45 = (v4987 + v4975)
   t46 = (v5001 + v4870)
   t47 = (v5039 + v4852)
   t48 = (v5047 * v4985)
   t49 = (v5039 + v4862)
   t50 = (v5053 - v5049)
   t51 = (v5030 + v4870)
   t52 = (v5069 + v5049)
   t53 = (v5077 + v5085)
   t54 = (v5108 * v4852)
   t55 = (v4852 + v5125)
   t56 = (v5133 * v4985)
   t57 = (v5125 + v4862)
   t58 = (v5145 - v5141)
   t59 = (v5116 + v4870)
   t60 = (v5161 + v5141)
   t61 = (v5169 + v5177)
   t62 = (v5223 * v4985)
   t63 = (v5231 - v5225)
   t64 = (v5249 + v5225)
   t65 = (v5257 + v5265)
   t66 = (v4862 - v5110)
   t67 = (v5315 * v4985)
   t68 = (v5323 - v5317)
   t69 = (v5354 + v5317)
   t70 = (v5404 * v5321)
   t71 = (v5432 + v5440)
   t72 = (v5110 + v3408)
   t73 = (v5900 * v5321)
   t74 = (v5931 + v5908)
   t75 = concat(extract<63:8>(v6854), 0x0)
   t76 = zext<?>(v6990)
   t77 = concat(extract<63:8>(v6991), 0x0)
   t78 = (v7099 ^ v7095)
   t79 = (v7101 * v7095)
   t80 = (v7112 >> 0x3c)
   t81 = (v7121 >> 0x20)
   t82 = (v7123 >> (zext<64>(extract<7:0>(v7114)) & 0x3f))
   t83 = (v7139 ^ v7137)
   t84 = (v7141 * v7137)
   t85 = (v7152 >> 0x3c)
   t86 = (v7161 >> 0x20)
   t87 = (v7163 >> (zext<64>(extract<7:0>(v7154)) & 0x3f))
   t88 = (v7130 ^ v7108)
   t89 = (v7177 * v7095)
   t90 = (v7170 ^ v7148)
   t91 = (v7188 * v7137)
   t92 = (v7195 ^ v7184)
   t93 = concat(0x0, ((v7251 == 1) ? 0x1 : 0x0))
   t94 = (v7263 ^ v7259)
   t95 = (v7265 * v7259)
   t96 = (v7276 >> 0x3c)
   t97 = (v7285 >> 0x20)
   t98 = (v7287 >> (zext<64>(extract<7:0>(v7278)) & 0x3f))
   t99 = (v7294 ^ v7272)
  t100 = (v7324 * v7259)
  t101 = (v7331 ^ v7184)
  t102 = concat(extract<63:8>(v7303), ((v7350 == 1) ? 0x1 : 0x0))
  t103 = (v7261 ^ v7358)
  t104 = (v7360 * v7358)
  t105 = (v7371 >> 0x3c)
  t106 = (v7380 >> 0x20)
  t107 = (v7382 >> (zext<64>(extract<7:0>(v7373)) & 0x3f))
  t108 = (v7389 ^ v7367)
  t109 = (v7396 * v7358)
  t110 = (v7403 ^ v7184)
  t111 = zext<?>(v7414)
  t112 = concat(extract<63:8>(v7415), (((v7350 == 1) ? 0x1 : 0x0) & ((v7251 == 1) ? 0x1 : 0x0)))
  t113 = concat(extract<63:8>(v7303), ((v7432 == 1) ? 0x1 : 0x0))
  t114 = (v7514 * v3447)
  t115 = (v7516 >> 0x20)
  t116 = (v7540 ^ v7538)
  t117 = (v7542 * v7538)
  t118 = (v7553 >> 0x3c)
  t119 = (v7562 >> 0x20)
  t120 = (v7564 >> (zext<64>(extract<7:0>(v7555)) & 0x3f))
  t121 = (v7571 ^ v7549)
  t122 = (v7596 * v7538)
  t123 = (v7609 ^ v7607)
  t124 = (v7611 * v7607)
  t125 = (v7622 >> 0x3c)
  t126 = (v7631 >> 0x20)
  t127 = (v7633 >> (zext<64>(extract<7:0>(v7624)) & 0x3f))
  t128 = (v7640 ^ v7618)
  t129 = (v7647 * v7607)
  t130 = (v7654 ^ v7603)
  t131 = (v7665 ^ v7658)
  t132 = (v7676 ^ v7674)
  t133 = (v7678 * v7674)
  t134 = (v7689 >> 0x3c)
  t135 = (v7698 >> 0x20)
  t136 = (v7700 >> (zext<64>(extract<7:0>(v7691)) & 0x3f))
  t137 = (v7707 ^ v7685)
  t138 = (v7714 * v7674)
  t139 = (v7721 ^ v7603)
  t140 = (v7734 ^ v7732)
  t141 = (v7747 * v7732)
  t142 = (v7758 >> 0x3c)
  t143 = (v7767 >> 0x20)
  t144 = (v7769 >> (zext<64>(extract<7:0>(v7760)) & 0x3f))
  t145 = (v7783 ^ v7725)
  t146 = (v7785 | v7667)
  t147 = (v7776 ^ v7754)
  t148 = (v7799 * v7732)
  t149 = (v7806 ^ v7603)
  t150 = (v7817 ^ v7810)
  t151 = concat(extract<63:8>(v7415), ((((v7350 == 1) ? 0x1 : 0x0) & ((v7251 == 1) ? 0x1 : 0x0)) & ((v7432 == 1) ? 0x1 : 0x0)))
  t152 = zext<?>(v7834)
  t153 = zext<?>(v7837)
  t154 = (v7819 | v7792)
  t155 = concat(0x94772aceab6ea7, ((v7912 == 0) ? 0x1 : 0x0))
  t156 = (v7918 >> 0x3e)
  t157 = (v7927 >> 0x34)
  t158 = zext<?>(v7940)
  t159 = zext<?>(v7943)
  t160 = concat(0x0, ((v7960 == 1) ? 0x1 : 0x0))
  t161 = (v7985 >> 0x2a)
  t162 = zext<?>(v7996)
  t163 = concat(0x0, ((v8024 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((v8024 == 0) ? 0x1 : 0x0))
  t165 = zext<?>(v8030)
  t166 = zext<?>(v8033)
  t167 = zext<?>(v8041)
  t168 = zext<?>(v8049)
  t169 = concat(0x0, (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0))))
  t171 = concat(extract<63:8>(v7931), ((v8077 == 0) ? 0x1 : 0x0))
  t172 = concat(0x0, ((v8077 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))))
  t174 = concat(0x0, ((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)))
  t176 = concat(0x0, ((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1))
  t177 = concat(0x0, (((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2))
  t178 = concat(0x0, ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1))
  t179 = (v8126 >> 0x3f)
  t180 = zext<?>(v8137)
  t181 = concat(extract<63:8>(v8138), (extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)))
  t182 = concat(extract<63:8>(v8138), ((extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v8130)))
  t183 = concat(extract<63:8>(v8138), (((extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v8130)) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)))
  t184 = concat(extract<63:8>(v8138), ((((extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v8130)) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) ^ 0x1))
  t185 = concat(extract<63:8>(v8138), (((((extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v8130)) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v7912 == 0) ? 0x1 : 0x0)))
  t186 = zext<?>(v8175)
  t187 = concat(extract<63:8>(v8176), (extract<7:0>(v8130) ^ (((((extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v8130)) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v7912 == 0) ? 0x1 : 0x0))))
  t188 = concat(extract<63:8>(v8176), ((extract<7:0>(v8130) ^ (((((extract<7:0>(v8130) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v8130)) ^ ((((((((v8077 == 1) ? 0x1 : 0x0) & (((v8024 == 0) ? 0x1 : 0x0) | (((v8024 == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))) | ((v8077 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7920)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v7912 == 0) ? 0x1 : 0x0))) & extract<7:0>(v8130)))
  t189 = zext<?>(v8269)
  t190 = zext<?>(v8322)
  t191 = zext<?>(v8325)
  t192 = (v8326 + v8326)
  t193 = (v8341 + v8320)
  t194 = (v8343 - v8333)
  t195 = (v8363 & v8361)
  t196 = (v8351 & v8361)
  t197 = (v8379 >> 0x22)
  t198 = (v8320 >> 0x21)
  t199 = zext<?>(v8395)
  t200 = zext<?>(v8411)
  t201 = (v8353 & v8361)
  t202 = zext<?>(v8435)
  t203 = zext<?>(v8459)
  t204 = (v8460 << 0x22)
  t205 = (v8468 | v8420)
  t206 = -(v8475)
  t207 = (v8518 | v8520)
  t208 = (v8128 + v8520)
  t209 = (v8529 - v8522)
  t210 = zext<?>(v8543)
  t211 = (v8544 + v8533)
  t212 = zext<?>(v8548)
  t213 = (v8546 - v8549)
  t214 = (v8566 * v8568)
  t215 = (v8568 + v8508)
  t216 = (v8599 + v8607)
  t217 = (v8570 + v8599)
  t218 = (v8520 & v8361)
  t219 = (v8531 & v8361)
  t220 = (v8541 & v8361)
  t221 = (v8556 & v8361)
  t222 = (v8659 >> 0x22)
  t223 = (v8696 >> 0x22)
  t224 = zext<?>(v8705)
  t225 = zext<?>(v8708)
  t226 = concat(0x0, (((~(v8725) & ~(v8729)) == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((~(v8742) & ~(v8746)) == 1) ? 0x1 : 0x0))
  t228 = (v8558 & v8750)
  t229 = zext<?>(v8767)
  t230 = zext<?>(v8776)
  t231 = zext<?>(v8814)
  t232 = zext<?>(v8823)
  t233 = (v8824 << 0x22)
  t234 = (v8832 + v8752)
  t235 = (v8847 + 0x1)
  t236 = (v8856 << 0x20)
  t237 = zext<?>(v8865)
  t238 = (v8858 | v8866)
  t239 = (v8839 + v8599)
  t240 = (v8868 & v8913)
  t241 = zext<?>(v8922)
  t242 = (v8870 & v8750)
  t243 = zext<?>(v8945)
  t244 = (v8946 << 0x22)
  t245 = (v8954 + v8930)
  t246 = (v8961 + v8599)
  t247 = zext<?>(v9294)
  t248 = concat(0x0, ((v7432 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((v7432 == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, ((((v7432 == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)) & ((v7251 == 1) ? 0x1 : 0x0)))
  t251 = zext<?>(v9557)
  t252 = zext<?>(v9560)
  t253 = -(v9665)
  t254 = (v9681 * v9665)
  t255 = (v9779 >> 0x11)
  t256 = (v9781 & v9788)
  t257 = zext<?>(v9853)
  t258 = (v9790 | v9854)
  t259 = (v9868 & v9842)
  t260 = (v9877 + 0x10)
  t261 = concat(0x0, (((~(v9903) & ~(v9907)) == 1) ? 0x1 : 0x0))
  t262 = (v9879 & v9911)
  t263 = zext<?>(v9928)
  t264 = (v9937 >> 0x33)
  t265 = zext<?>(v10015)
  t266 = zext<?>(v10024)
  t267 = (v10025 << 0x22)
  t268 = (v9913 - v9824)
  t269 = (v10040 + v10033)
  t270 = zext<?>(v10122)
  t271 = zext<?>(v10131)
  t272 = (v10140 * v10132)
  t273 = (v10146 * v10132)
  t274 = (v10148 + v10120)
  t275 = (v10236 + v10142)
  t276 = (v10261 * v10263)
  t277 = (v10777 * v10779)
  t278 = (v10798 * v10796)
  t279 = (v10800 + v10781)
  t280 = (v10792 * v10775)
  t281 = (v10816 * v10779)
  t282 = (v10818 + v10812)
  t283 = (v10840 + v10822)
  t284 = (v10869 + v10861)
  t285 = (v10779 * v10796)
  t286 = (v10885 + v10879)
  t287 = (v11347 - v11345)
  t288 = (v11373 - v11363)
  t289 = (v11388 + v11380)
  t290 = (v11424 - v11363)
  t291 = (v12483 * v12481)
  t292 = (v12489 >> 0x20)
  t293 = (v12498 >> 0x3c)
  t294 = (v12491 >> (zext<64>(extract<7:0>(v12500)) & 0x3f))
  t295 = (v12507 ^ v12485)
  t296 = (v12514 * v12481)
  t297 = (v12521 ^ v12479)
  t298 = concat(extract<63:8>(v12419), 0x0)
  t299 = (v12536 * v12525)
  t300 = (v12542 ^ v12479)
  t301 = (v12544 ^ v12538)
  t302 = (v12558 * v12525)
  t303 = (v12564 - v12560)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<31:0>(v2055)
  t389 = (v2794 >> 0x1f)
  t390 = extract<63:56>(v2953)
  t391 = extract<55:48>(v2953)
  t392 = extract<47:40>(v2953)
  t393 = extract<39:32>(v2953)
  t394 = extract<31:24>(v2952)
  t395 = extract<23:16>(v2952)
  t396 = extract<15:8>(v2952)
  t397 = extract<63:56>(v3211)
  t398 = extract<55:48>(v3211)
  t399 = extract<47:40>(v3211)
  t400 = extract<39:32>(v3211)
  t401 = extract<31:24>(v3211)
  t402 = extract<23:16>(v3211)
  t403 = extract<15:8>(v3211)
  t404 = extract<63:56>(v3250)
  t405 = extract<55:48>(v3250)
  t406 = extract<47:40>(v3250)
  t407 = extract<39:32>(v3250)
  t408 = extract<31:24>(v3250)
  t409 = extract<23:16>(v3250)
  t410 = extract<15:8>(v3250)
  t411 = extract<63:56>(v3263)
  t412 = extract<55:48>(v3263)
  t413 = extract<47:40>(v3263)
  t414 = extract<39:32>(v3263)
  t415 = extract<31:24>(v3263)
  t416 = extract<23:16>(v3263)
  t417 = extract<15:8>(v3263)
  t418 = extract<63:56>(v3276)
  t419 = extract<55:48>(v3276)
  t420 = extract<47:40>(v3276)
  t421 = extract<39:32>(v3276)
  t422 = extract<31:24>(v3276)
  t423 = extract<23:16>(v3276)
  t424 = extract<15:8>(v3276)
  t425 = extract<63:56>(v3330)
  t426 = extract<55:48>(v3330)
  t427 = extract<47:40>(v3330)
  t428 = extract<39:32>(v3330)
  t429 = extract<31:24>(v3330)
  t430 = extract<23:16>(v3330)
  t431 = extract<15:8>(v3330)
  t432 = extract<63:56>(v3356)
  t433 = extract<55:48>(v3356)
  t434 = extract<47:40>(v3356)
  t435 = extract<39:32>(v3356)
  t436 = extract<31:24>(v3356)
  t437 = extract<23:16>(v3356)
  t438 = extract<15:8>(v3356)
  t439 = extract<63:56>(v3369)
  t440 = extract<55:48>(v3369)
  t441 = extract<47:40>(v3369)
  t442 = extract<39:32>(v3369)
  t443 = extract<31:24>(v3369)
  t444 = extract<23:16>(v3369)
  t445 = extract<15:8>(v3369)
  t446 = extract<63:56>(v3395)
  t447 = extract<55:48>(v3395)
  t448 = extract<47:40>(v3395)
  t449 = extract<39:32>(v3395)
  t450 = extract<31:24>(v3395)
  t451 = extract<23:16>(v3395)
  t452 = extract<15:8>(v3395)
  t453 = extract<63:56>(v3408)
  t454 = extract<55:48>(v3408)
  t455 = extract<47:40>(v3408)
  t456 = extract<39:32>(v3408)
  t457 = extract<31:24>(v3408)
  t458 = extract<23:16>(v3408)
  t459 = extract<15:8>(v3408)
  t460 = extract<63:56>(v3447)
  t461 = extract<55:48>(v3447)
  t462 = extract<47:40>(v3447)
  t463 = extract<39:32>(v3447)
  t464 = extract<31:24>(v3447)
  t465 = extract<23:16>(v3447)
  t466 = extract<15:8>(v3447)
  t467 = (0x1 | v2952)
  t468 = extract<63:56>(v3841)
  t469 = extract<55:48>(v3841)
  t470 = extract<47:40>(v3841)
  t471 = extract<39:32>(v3841)
  t472 = extract<31:24>(v3840)
  t473 = extract<23:16>(v3840)
  t474 = extract<15:8>(v3840)
  t475 = extract<63:56>(v4933)
  t476 = extract<55:48>(v4933)
  t477 = extract<47:40>(v4933)
  t478 = extract<39:32>(v4933)
  t479 = extract<31:24>(v4933)
  t480 = extract<23:16>(v4933)
  t481 = extract<15:8>(v4933)
  t482 = extract<63:56>(v5009)
  t483 = extract<55:48>(v5009)
  t484 = extract<47:40>(v5009)
  t485 = extract<39:32>(v5009)
  t486 = extract<31:24>(v5009)
  t487 = extract<23:16>(v5009)
  t488 = extract<15:8>(v5009)
  t489 = extract<63:56>(v5089)
  t490 = extract<55:48>(v5089)
  t491 = extract<47:40>(v5089)
  t492 = extract<39:32>(v5089)
  t493 = extract<31:24>(v5089)
  t494 = extract<23:16>(v5089)
  t495 = extract<15:8>(v5089)
  t496 = extract<63:56>(v5181)
  t497 = extract<55:48>(v5181)
  t498 = extract<47:40>(v5181)
  t499 = extract<39:32>(v5181)
  t500 = extract<31:24>(v5181)
  t501 = extract<23:16>(v5181)
  t502 = extract<15:8>(v5181)
  t503 = extract<63:56>(v5269)
  t504 = extract<55:48>(v5269)
  t505 = extract<47:40>(v5269)
  t506 = extract<39:32>(v5269)
  t507 = extract<31:24>(v5269)
  t508 = extract<23:16>(v5269)
  t509 = extract<15:8>(v5269)
  t510 = extract<63:56>(v5300)
  t511 = extract<55:48>(v5300)
  t512 = extract<47:40>(v5300)
  t513 = extract<39:32>(v5300)
  t514 = extract<31:24>(v5300)
  t515 = extract<23:16>(v5300)
  t516 = extract<15:8>(v5300)
  t517 = extract<63:56>(v5339)
  t518 = extract<55:48>(v5339)
  t519 = extract<47:40>(v5339)
  t520 = extract<39:32>(v5339)
  t521 = extract<31:24>(v5339)
  t522 = extract<23:16>(v5339)
  t523 = extract<15:8>(v5339)
  t524 = extract<63:56>(v5362)
  t525 = extract<55:48>(v5362)
  t526 = extract<47:40>(v5362)
  t527 = extract<39:32>(v5362)
  t528 = extract<31:24>(v5362)
  t529 = extract<23:16>(v5362)
  t530 = extract<15:8>(v5362)
  t531 = extract<31:0>(v6903)
  t532 = (v7236 - v7243)
  t533 = ((v7251 == 1) ? 0x1 : 0x0)
  t534 = (v7335 - v7342)
  t535 = ((v7350 == 1) ? 0x1 : 0x0)
  t536 = extract<31:0>(v7352)
  t537 = (v7407 - v7424)
  t538 = ((v7432 == 1) ? 0x1 : 0x0)
  t539 = extract<63:56>(v7516)
  t540 = extract<55:48>(v7516)
  t541 = extract<47:40>(v7516)
  t542 = extract<39:32>(v7516)
  t543 = extract<31:24>(v7516)
  t544 = extract<23:16>(v7516)
  t545 = extract<15:8>(v7516)
  t546 = extract<63:56>(v7531)
  t547 = extract<55:48>(v7531)
  t548 = extract<47:40>(v7531)
  t549 = extract<39:32>(v7531)
  t550 = extract<31:24>(v7531)
  t551 = extract<23:16>(v7531)
  t552 = extract<15:8>(v7531)
  t553 = ((((v7350 == 1) ? 0x1 : 0x0) & ((v7251 == 1) ? 0x1 : 0x0)) & ((v7432 == 1) ? 0x1 : 0x0))
  t554 = zext<?>(v7833)
  t555 = (v7834 | 0x1)
  t556 = extract<31:0>((v7531 + v7938))
  t557 = (v7940 & 0x3ff)
  t558 = (v7943 - 0x3f9)
  t559 = (extract<31:0>(v7989) + extract<31:0>(v7983))
  t560 = (v7996 & 0x3ff)
  t561 = extract<31:0>(v8026)
  t562 = (v8030 & extract<31:0>(v7983))
  t563 = (v8033 | extract<31:0>(v8028))
  t564 = (v8041 + extract<31:0>(v7931))
  t565 = (v8049 & 0x3ff)
  t566 = extract<31:0>(v8130)
  t567 = zext<?>(v8268)
  t568 = extract<31:24>(v8269)
  t569 = extract<23:16>(v8269)
  t570 = extract<15:8>(v8269)
  t571 = extract<31:0>(v8320)
  t572 = (v8322 & 0xe75fc75a)
  t573 = (extract<31:0>(v8388) & 0x32f7f523)
  t574 = (v8372 - v8365)
  t575 = (extract<31:0>(v8381) + zext<?>(v8405))
  t576 = (v8372 - v8420)
  t577 = (v8411 - (v8395 + zext<?>(v8429)))
  t578 = (v8435 + 0x197bfa91)
  t579 = extract<31:0>((0x1 + v8516))
  t580 = (extract<31:0>(v8533) & v8543)
  t581 = extract<63:56>(v8574)
  t582 = extract<55:48>(v8574)
  t583 = extract<47:40>(v8574)
  t584 = extract<39:32>(v8574)
  t585 = extract<31:24>(v8574)
  t586 = extract<23:16>(v8574)
  t587 = extract<15:8>(v8574)
  t588 = extract<31:0>(v8698)
  t589 = (v8705 | extract<31:0>(v8689))
  t590 = (v8661 - v8668)
  t591 = (v8675 - v8668)
  t592 = (v8682 - v8752)
  t593 = ((extract<31:0>(v8748) + v8708) + zext<?>(v8761))
  t594 = (extract<31:0>(v8698) + extract<31:0>(v8689))
  t595 = (v8682 - v8675)
  t596 = ((v8776 + extract<31:0>(v8731)) + zext<?>(v8787))
  t597 = (v8814 - v8767)
  t598 = extract<31:0>(v7516)
  t599 = (extract<31:0>(v8849) >> 0x2)
  t600 = (v8930 - v8915)
  t601 = (v8922 + zext<?>(v8939))
  t602 = extract<63:56>(v9051)
  t603 = extract<55:48>(v9051)
  t604 = extract<47:40>(v9051)
  t605 = extract<39:32>(v9051)
  t606 = extract<31:24>(v9051)
  t607 = extract<23:16>(v9051)
  t608 = extract<15:8>(v9051)
  t609 = ((((v7432 == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)) & ((v7251 == 1) ? 0x1 : 0x0))
  t610 = zext<?>(v9556)
  t611 = (v9557 | 0x1)
  t612 = (extract<31:0>(v9851) << 0xf)
  t613 = -(v9870)
  t614 = (v9913 - 0x10)
  t615 = (extract<31:0>(v9909) + zext<?>(v9922))
  t616 = (v9861 - v9854)
  t617 = extract<63:56>(v9969)
  t618 = extract<55:48>(v9969)
  t619 = extract<47:40>(v9969)
  t620 = extract<39:32>(v9969)
  t621 = extract<31:24>(v9969)
  t622 = extract<23:16>(v9969)
  t623 = extract<15:8>(v9969)
  t624 = extract<63:56>(v9769)
  t625 = extract<55:48>(v9769)
  t626 = extract<47:40>(v9769)
  t627 = extract<39:32>(v9769)
  t628 = extract<31:24>(v9769)
  t629 = extract<23:16>(v9769)
  t630 = extract<15:8>(v9769)
  t631 = (extract<31:0>(v9939) + zext<?>(v9948))
  t632 = (v10015 + v9928)
  t633 = (0x1e306cb4 + extract<31:0>(v10120))
  t634 = (v10122 + 0x72c924bd)
  t635 = extract<63:56>(v10240)
  t636 = extract<55:48>(v10240)
  t637 = extract<47:40>(v10240)
  t638 = extract<39:32>(v10240)
  t639 = extract<31:24>(v10240)
  t640 = extract<23:16>(v10240)
  t641 = extract<15:8>(v10240)
  t642 = extract<63:56>(v10548)
  t643 = extract<55:48>(v10548)
  t644 = extract<47:40>(v10548)
  t645 = extract<39:32>(v10548)
  t646 = extract<31:24>(v10548)
  t647 = extract<23:16>(v10548)
  t648 = extract<15:8>(v10548)
  t649 = extract<63:56>(v10684)
  t650 = extract<55:48>(v10684)
  t651 = extract<47:40>(v10684)
  t652 = extract<39:32>(v10684)
  t653 = extract<31:24>(v10684)
  t654 = extract<23:16>(v10684)
  t655 = extract<15:8>(v10684)
  t656 = extract<63:56>(v10715)
  t657 = extract<55:48>(v10715)
  t658 = extract<47:40>(v10715)
  t659 = extract<39:32>(v10715)
  t660 = extract<31:24>(v10715)
  t661 = extract<23:16>(v10715)
  t662 = extract<15:8>(v10715)
  t663 = extract<63:56>(v10933)
  t664 = extract<55:48>(v10933)
  t665 = extract<47:40>(v10933)
  t666 = extract<39:32>(v10933)
  t667 = extract<31:24>(v10933)
  t668 = extract<23:16>(v10933)
  t669 = extract<15:8>(v10933)
  t670 = extract<63:56>(v11073)
  t671 = extract<55:48>(v11073)
  t672 = extract<47:40>(v11073)
  t673 = extract<39:32>(v11073)
  t674 = extract<31:24>(v11073)
  t675 = extract<23:16>(v11073)
  t676 = extract<15:8>(v11073)
  t677 = extract<63:56>(v11470)
  t678 = extract<55:48>(v11470)
  t679 = extract<47:40>(v11470)
  t680 = extract<39:32>(v11470)
  t681 = extract<31:24>(v11470)
  t682 = extract<23:16>(v11470)
  t683 = extract<15:8>(v11470)
  t684 = extract<63:56>(v12419)
  t685 = extract<55:48>(v12419)
  t686 = extract<47:40>(v12419)
  t687 = extract<39:32>(v12419)
  t688 = extract<31:24>(v12419)
  t689 = extract<23:16>(v12419)
  t690 = extract<15:8>(v12419)
  t691 = extract<7:0>(v12560)
  t692 = (0x2 * extract<7:0>(v12560))
  t693 = (0x3 * extract<7:0>(v12560))
  t694 = (0x4 * extract<7:0>(v12560))
  t695 = (0x5 * extract<7:0>(v12560))
  t696 = (0x6 * extract<7:0>(v12560))
  t697 = (0x7 * extract<7:0>(v12560))
  t698 = (0x8 * extract<7:0>(v12560))
  t699 = (0x9 * extract<7:0>(v12560))
  t700 = (0xa * extract<7:0>(v12560))
  t701 = (0xb * extract<7:0>(v12560))
  t702 = (0xc * extract<7:0>(v12560))
  t703 = (0xd * extract<7:0>(v12560))
  t704 = (0xe * extract<7:0>(v12560))
  t705 = (0xf * extract<7:0>(v12560))
  t706 = (0x10 * extract<7:0>(v12560))
  t707 = (0x11 * extract<7:0>(v12560))
  t708 = (0x12 * extract<7:0>(v12560))
  t709 = (0x13 * extract<7:0>(v12560))
  t710 = (0x14 * extract<7:0>(v12560))
  t711 = (0x15 * extract<7:0>(v12560))
  t712 = (0x16 * extract<7:0>(v12560))
  t713 = (0x17 * extract<7:0>(v12560))
  t714 = (0x18 * extract<7:0>(v12560))
  t715 = (0x19 * extract<7:0>(v12560))
  t716 = (0x1a * extract<7:0>(v12560))
  t717 = (0x1b * extract<7:0>(v12560))
  t718 = (0x1c * extract<7:0>(v12560))
  t719 = (0x1d * extract<7:0>(v12560))
  t720 = (0x1e * extract<7:0>(v12560))
  t721 = (0x1f * extract<7:0>(v12560))
  t722 = (0x20 * extract<7:0>(v12560))
  t723 = (0x21 * extract<7:0>(v12560))
  t724 = (0x22 * extract<7:0>(v12560))
  t725 = (0x23 * extract<7:0>(v12560))
  t726 = (0x24 * extract<7:0>(v12560))
  t727 = (0x25 * extract<7:0>(v12560))
  t728 = (0x26 * extract<7:0>(v12560))
  t729 = (0x27 * extract<7:0>(v12560))
  t730 = (0x28 * extract<7:0>(v12560))
  t731 = (0x29 * extract<7:0>(v12560))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d2a5d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c5ed18: mov rbp, rsp
    rbp = v2770;

    // 0x141c5ed27: mov r14d, dword ptr [r12 + 0x100]
    r14 = t1;

    // 0x141c5ed2f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141c5ed47: mov r10, rax
    r10 = v2792;

    // 0x141c5ed4a: mov r8, rax
    r8 = v2792;

    // 0x141c5ed62: mov rcx, rdi
    rcx = v2856;

    // 0x141c5ed6c: mov rcx, r8
    rcx = v2821;

    // 0x141c5ed6f: mov r13, r8
    r13 = v2821;

    // 0x141c5eda1: or rsi, r9
    rsi = v2936;

    // 0x141c5eda4: mov rax, r14
    rax = v2795;

    // 0x141c5eda7: shr eax, 0x1f
    rax = t2;

    // 0x141c5edae: mov r9, r12
    r9 = v2673;

    // 0x141c5edbb: imul r14, rax
    r14 = t3;

    // 0x141c5edd6: mov r12, rdi
    r12 = v3015;

    // 0x141c5ee17: or rdi, r12
    rdi = v3072;

    // 0x141c5ee24: sub r15, r14
    r15 = t4;

    // 0x141c5ee27: imul r15, rdi
    r15 = v3102;

    // 0x141c5ee2b: mov r12, rdi
    r12 = v3085;

    // 0x141c5ee4b: lea rdx, [r14 + rsi]
    rdx = t5;

    // 0x141c5ee63: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x141c5ee6d: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x141c5ee8e: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x141c5ee99: mov rsi, qword ptr [r9 + 0x50]
    rsi = v2054;

    // 0x141c5eea4: mov rsi, qword ptr [r9 + 0x88]
    rsi = v2058;

    // 0x141c5eeb2: mov r13, qword ptr [r9 + 0xa8]
    r13 = v2315;

    // 0x141c5eeb9: mov rsi, qword ptr [r9 + 0xc0]
    rsi = v2390;

    // 0x141c5eee3: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x141c5eef1: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2406;

    // 0x141c5eefc: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v2053;

    // 0x141c5ef0a: mov rsi, qword ptr [r9 + 0x120]
    rsi = v2057;

    // 0x141c5ef26: mov rsi, qword ptr [r9 + 0x150]
    rsi = v2403;

    // 0x141c5ef34: mov rsi, qword ptr [r9 + 0x158]
    rsi = v2059;

    // 0x141c5ef5e: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x141c5efa0: mov r10, rdx
    r10 = v3486;

    // 0x141c5efa3: mov r9, rdx
    r9 = v3486;

    // 0x141c5efa6: xor r10, r8
    r10 = v3505;

    // 0x141c5efad: mov rcx, r10
    rcx = v3518;

    // 0x141c5efb4: mov rdx, r10
    rdx = v3518;

    // 0x141c5efc2: or rax, rsi
    rax = v3496;

    // 0x141c5efd6: mov r10, r9
    r10 = v3509;

    // 0x141c5efd9: xor r10, r8
    r10 = v3572;

    // 0x141c5efe0: mov rcx, r10
    rcx = v3583;

    // 0x141c5efe7: mov rsi, r10
    rsi = v3583;

    // 0x141c5f005: mov r10, r9
    r10 = v3509;

    // 0x141c5f00f: xor r10, r8
    r10 = v3630;

    // 0x141c5f016: mov rcx, r10
    rcx = v3652;

    // 0x141c5f01d: mov r11, r10
    r11 = v3652;

    // 0x141c5f052: mov rsi, r14
    rsi = v3717;

    // 0x141c5f05a: or r8, rcx
    r8 = v3683;

    // 0x141c5f070: mov r10, r9
    r10 = v3509;

    // 0x141c5f073: xor r10, r8
    r10 = v3752;

    // 0x141c5f07a: mov rcx, r10
    rcx = v3763;

    // 0x141c5f081: mov r11, r10
    r11 = v3763;

    // 0x141c5f0b4: or edi, dword ptr [rbp - 0x78]
    rdi = t6;

    // 0x141c5f0b7: imul rsi, rdi
    rsi = t7;

    // 0x141c5f0c9: add rax, rsi
    rax = t8;

    // 0x141c5f0cc: sub rcx, rsi
    rcx = t9;

    // 0x141c5f0cf: imul rcx, r12
    rcx = v3881;

    // 0x141c5f0e0: mov rsi, rcx
    rsi = v3893;

    // 0x141c5f0e3: mov r11, rcx
    r11 = v3893;

    // 0x141c5f0e6: xor rsi, rax
    rsi = v3895;

    // 0x141c5f0ed: mov rcx, rsi
    rcx = v3908;

    // 0x141c5f0f4: mov rdx, rsi
    rdx = v3908;

    // 0x141c5f108: mov r10, r11
    r10 = v3899;

    // 0x141c5f10b: mov rbx, r11
    rbx = v3899;

    // 0x141c5f10e: xor r10, r8
    r10 = v3937;

    // 0x141c5f115: mov rcx, r10
    rcx = v3950;

    // 0x141c5f11c: mov r11, r10
    r11 = v3950;

    // 0x141c5f13e: mov r9, qword ptr [rbp - 0x68]
    r9 = v2797;

    // 0x141c5f145: mov r12, r14
    r12 = v3717;

    // 0x141c5f15b: mov r14, r11
    r14 = v3997;

    // 0x141c5f171: mov r8, rsi
    r8 = v4058;

    // 0x141c5f189: mov rsi, rbx
    rsi = v3941;

    // 0x141c5f18c: mov r15, rbx
    r15 = v3941;

    // 0x141c5f193: xor rsi, rdx
    rsi = v4077;

    // 0x141c5f19a: mov rcx, rsi
    rcx = v4101;

    // 0x141c5f1a1: mov r11, rsi
    r11 = v4101;

    // 0x141c5f1b2: mov rbx, r14
    rbx = v4039;

    // 0x141c5f1e4: mov r11, r15
    r11 = v4081;

    // 0x141c5f1e7: xor r11, rsi
    r11 = v4196;

    // 0x141c5f1ee: mov rcx, r11
    rcx = v4207;

    // 0x141c5f1f5: mov r14, r11
    r14 = v4207;

    // 0x141c5f22b: or rcx, rdx
    rcx = v4286;

    // 0x141c5f235: or rdi, r8
    rdi = t10;

    // 0x141c5f238: or rdi, rcx
    rdi = t11;

    // 0x141c5f23f: imul rcx, rdi
    rcx = t12;

    // 0x141c5f243: mov rbx, rdi
    rbx = v4313;

    // 0x141c5f24d: mov rsi, rdx
    rsi = v4328;

    // 0x141c5f256: mov r11, rsi
    r11 = v4332;

    // 0x141c5f259: sub r10, rcx
    r10 = t13;

    // 0x141c5f25f: add rax, rcx
    rax = t14;

    // 0x141c5f262: mov r8, qword ptr [rbp - 0x10]
    r8 = v3085;

    // 0x141c5f266: imul r10, r8
    r10 = v4350;

    // 0x141c5f26a: add rax, r10
    rax = t15;

    // 0x141c5f285: mov rsi, r9
    rsi = v4003;

    // 0x141c5f29c: mov r9, r12
    r9 = v4014;

    // 0x141c5f29f: imul r10, rdi
    r10 = t16;

    // 0x141c5f2a6: sub rcx, r10
    rcx = t17;

    // 0x141c5f2ac: add rax, r10
    rax = t18;

    // 0x141c5f2af: imul rcx, r8
    rcx = v4446;

    // 0x141c5f2b3: add rax, rcx
    rax = t19;

    // 0x141c5f2dc: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3291;

    // 0x141c5f304: imul rcx, rbx
    rcx = t20;

    // 0x141c5f30b: sub rax, rcx
    rax = t21;

    // 0x141c5f311: add r10, rcx
    r10 = t22;

    // 0x141c5f314: mov r12, r8
    r12 = v4374;

    // 0x141c5f317: imul rax, r8
    rax = v4561;

    // 0x141c5f31b: add r10, rax
    r10 = t23;

    // 0x141c5f350: imul r10, rbx
    r10 = t24;

    // 0x141c5f35b: sub rcx, r10
    rcx = t25;

    // 0x141c5f365: add rax, r10
    rax = t26;

    // 0x141c5f368: imul rcx, r8
    rcx = v4658;

    // 0x141c5f36c: add rax, rcx
    rax = t27;

    // 0x141c5f39c: imul r10, rbx
    r10 = t28;

    // 0x141c5f3a3: sub rcx, r10
    rcx = t29;

    // 0x141c5f3a9: add rax, r10
    rax = t30;

    // 0x141c5f3ac: imul rcx, r8
    rcx = v4759;

    // 0x141c5f3b0: add rax, rcx
    rax = t31;

    // 0x141c5f3d9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3343;

    // 0x141c5f3e1: mov rcx, rdi
    rcx = v4520;

    // 0x141c5f3e4: add rax, rdi
    rax = v4520;

    // 0x141c5f3eb: mov rax, qword ptr [rbp - 0xa8]
    rax = v3408;

    // 0x141c5f3f2: sub rcx, rax
    rcx = t32;

    // 0x141c5f3f5: mov r15, rdx
    r15 = v4328;

    // 0x141c5f3f8: sub r15, rax
    r15 = t33;

    // 0x141c5f3fb: mov rdx, rax
    rdx = v4850;

    // 0x141c5f418: lea r10, [rax + rcx]
    r10 = t34;

    // 0x141c5f41c: imul r10, rbx
    r10 = t35;

    // 0x141c5f420: add rax, r15
    rax = t36;

    // 0x141c5f423: sub rax, r10
    rax = t37;

    // 0x141c5f426: add rdi, rdx
    rdi = t38;

    // 0x141c5f429: add rdi, r10
    rdi = t39;

    // 0x141c5f42c: imul rax, r8
    rax = v4905;

    // 0x141c5f430: add rdi, rax
    rdi = t40;

    // 0x141c5f444: mov r8, rsi
    r8 = v4411;

    // 0x141c5f464: lea r11, [rsi + rcx]
    r11 = t41;

    // 0x141c5f468: mov rdi, rbx
    rdi = v4326;

    // 0x141c5f46b: imul r11, rbx
    r11 = t42;

    // 0x141c5f46f: lea r14, [rsi + r15]
    r14 = t43;

    // 0x141c5f473: sub r14, r11
    r14 = t44;

    // 0x141c5f476: add r11, r9
    r11 = t45;

    // 0x141c5f479: add r11, rdx
    r11 = t46;

    // 0x141c5f49a: lea r11, [rax + rcx]
    r11 = t47;

    // 0x141c5f49e: imul r11, rdi
    r11 = t48;

    // 0x141c5f4a2: add rax, r15
    rax = t49;

    // 0x141c5f4a5: sub rax, r11
    rax = t50;

    // 0x141c5f4a8: add rbx, rdx
    rbx = t51;

    // 0x141c5f4ab: add rbx, r11
    rbx = t52;

    // 0x141c5f4ae: imul rax, r12
    rax = v5061;

    // 0x141c5f4b2: add rbx, rax
    rbx = t53;

    // 0x141c5f4bc: mov r13, rdi
    r13 = v4985;

    // 0x141c5f4bf: imul r13, rcx
    r13 = t54;

    // 0x141c5f4dd: add rcx, r11
    rcx = t55;

    // 0x141c5f4e0: imul rcx, rdi
    rcx = t56;

    // 0x141c5f4e4: add r11, r15
    r11 = t57;

    // 0x141c5f4e7: sub r11, rcx
    r11 = t58;

    // 0x141c5f4ea: add rax, rdx
    rax = t59;

    // 0x141c5f4ed: add rax, rcx
    rax = t60;

    // 0x141c5f4f0: imul r11, r12
    r11 = v5153;

    // 0x141c5f4f4: add rax, r11
    rax = t61;

    // 0x141c5f508: mov rbx, r8
    rbx = v4954;

    // 0x141c5f518: mov r8, qword ptr [rbp - 0x80]
    r8 = v4432;

    // 0x141c5f520: imul r11, rdi
    r11 = t62;

    // 0x141c5f524: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4348;

    // 0x141c5f52b: sub rcx, r11
    rcx = t63;

    // 0x141c5f52e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3289;

    // 0x141c5f535: add rax, r11
    rax = t64;

    // 0x141c5f538: imul rcx, r12
    rcx = v5239;

    // 0x141c5f53c: add rax, rcx
    rax = t65;

    // 0x141c5f546: sub r15, r13
    r15 = t66;

    // 0x141c5f549: imul r15, r12
    r15 = v5288;

    // 0x141c5f54d: imul r14, r12
    r14 = v4993;

    // 0x141c5f55c: imul rcx, rdi
    rcx = t67;

    // 0x141c5f560: mov r14, rdi
    r14 = v4985;

    // 0x141c5f566: sub rsi, rcx
    rsi = t68;

    // 0x141c5f569: imul rsi, r12
    rsi = v5331;

    // 0x141c5f577: add r9, rcx
    r9 = t69;

    // 0x141c5f58e: mov rdi, r8
    rdi = v5221;

    // 0x141c5f591: mov r12, r8
    r12 = v5221;

    // 0x141c5f5be: imul r11, r14
    r11 = t70;

    // 0x141c5f5c2: add rsi, r11
    rsi = t71;

    // 0x141c5f5e2: mov rdi, r8
    rdi = v5456;

    // 0x141c5f5e5: xor rdi, r11
    rdi = v5460;

    // 0x141c5f5ec: mov rcx, rdi
    rcx = v5471;

    // 0x141c5f5f3: mov r10, rdi
    r10 = v5471;

    // 0x141c5f607: mov rdx, r8
    rdx = v5456;

    // 0x141c5f60a: xor rdx, r9
    rdx = v5500;

    // 0x141c5f611: mov rcx, rdx
    rcx = v5511;

    // 0x141c5f618: mov rax, rdx
    rax = v5511;

    // 0x141c5f629: mov rdi, r10
    rdi = v5547;

    // 0x141c5f633: mov r10, r8
    r10 = v5456;

    // 0x141c5f640: add r13, qword ptr [rbp - 0xa8]
    r13 = t72;

    // 0x141c5f647: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3047;

    // 0x141c5f65c: mov rsi, rdi
    rsi = v5551;

    // 0x141c5f67e: mov rdx, r8
    rdx = v5456;

    // 0x141c5f685: xor rdx, rax
    rdx = v5626;

    // 0x141c5f68c: mov rcx, rdx
    rcx = v5648;

    // 0x141c5f693: mov rdi, rdx
    rdi = v5648;

    // 0x141c5f69a: shr rdi, cl
    rdi = v5663;

    // 0x141c5f6a9: mov r11, rsi
    r11 = v5608;

    // 0x141c5f6c8: mov rdi, rcx
    rdi = v5744;

    // 0x141c5f6dc: xor r8, rax
    r8 = v5759;

    // 0x141c5f6e3: mov rcx, r8
    rcx = v5768;

    // 0x141c5f6ea: mov rsi, r8
    rsi = v5768;

    // 0x141c5f727: mov r13, qword ptr [rbp - 0x18]
    r13 = v4831;

    // 0x141c5f72b: imul r13, rax
    r13 = v5865;

    // 0x141c5f73c: mov r8, qword ptr [rbp - 0x68]
    r8 = v2797;

    // 0x141c5f753: imul rcx, r14
    rcx = t73;

    // 0x141c5f774: add rdx, rcx
    rdx = t74;

    // 0x141c5f777: mov rdi, rbx
    rdi = v5584;

    // 0x141c5f77e: mov rax, qword ptr [rbp - 0x28]
    rax = v4348;

    // 0x141c5f785: sub rax, rdx
    rax = v5955;

    // 0x141c5f788: mov rcx, rax
    rcx = v5963;

    // 0x141c5f79c: add rsi, rdx
    rsi = v5983;

    // 0x141c5f79f: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3015;

    // 0x141c5f7aa: add rsi, rax
    rsi = v5991;

    // 0x141c5f7ce: mov r10, r8
    r10 = v5881;

    // 0x141c5f7f5: mov r9, rcx
    r9 = v6072;

    // 0x141c5f802: mov r12, qword ptr [rbp - 0x48]
    r12 = v3343;

    // 0x141c5f806: mov rsi, r12
    rsi = v6084;

    // 0x141c5f809: xor rsi, rax
    rsi = v6082;

    // 0x141c5f810: mov rcx, rsi
    rcx = v6095;

    // 0x141c5f817: mov r8, rsi
    r8 = v6095;

    // 0x141c5f825: mov r14, rdi
    r14 = v5947;

    // 0x141c5f828: add r9, rdx
    r9 = v6080;

    // 0x141c5f839: mov r15, r8
    r15 = v6156;

    // 0x141c5f846: mov rsi, r12
    rsi = v6084;

    // 0x141c5f849: xor rsi, rdx
    rsi = v6162;

    // 0x141c5f850: mov rcx, rsi
    rcx = v6173;

    // 0x141c5f857: mov rax, rsi
    rax = v6173;

    // 0x141c5f86b: mov r8, r12
    r8 = v6084;

    // 0x141c5f86e: xor r8, rdi
    r8 = v6202;

    // 0x141c5f875: mov rcx, r8
    rcx = v6213;

    // 0x141c5f87c: mov r9, r8
    r9 = v6213;

    // 0x141c5f8ae: mov rdi, r12
    rdi = v6084;

    // 0x141c5f8b1: xor rdi, rsi
    rdi = v6280;

    // 0x141c5f8b8: mov rcx, rdi
    rcx = v6291;

    // 0x141c5f8bf: mov r8, rdi
    r8 = v6291;

    // 0x141c5f8e0: sub r13, qword ptr [rbp - 0x98]
    r13 = v5871;

    // 0x141c5f8ef: mov r13, rbx
    r13 = v5999;

    // 0x141c5f91d: mov rdi, r12
    rdi = v6084;

    // 0x141c5f920: xor rdi, rdx
    rdi = v6416;

    // 0x141c5f927: mov rcx, rdi
    rcx = v6427;

    // 0x141c5f92e: mov r9, rdi
    r9 = v6427;

    // 0x141c5f95a: mov rdx, rax
    rdx = v6488;

    // 0x141c5f96b: mov r8, qword ptr [rbp - 0x38]
    r8 = v3941;

    // 0x141c5f96f: xor r8, rax
    r8 = v6508;

    // 0x141c5f976: mov rcx, r8
    rcx = v6519;

    // 0x141c5f97d: mov rdi, r8
    rdi = v6519;

    // 0x141c5f999: mov rbx, r14
    rbx = v6128;

    // 0x141c5f9ac: sub rdx, rsi
    rdx = v6592;

    // 0x141c5f9b3: add rdx, rsi
    rdx = v6566;

    // 0x141c5f9b6: sub rdi, rdx
    rdi = v6559;

    // 0x141c5f9d0: mov rdi, r12
    rdi = v6084;

    // 0x141c5f9d3: xor rdi, r11
    rdi = v6632;

    // 0x141c5f9da: mov rcx, rdi
    rcx = v6643;

    // 0x141c5f9e1: mov r8, rdi
    r8 = v6643;

    // 0x141c5f9f5: mov r15, r12
    r15 = v6084;

    // 0x141c5f9f8: mov r14, r12
    r14 = v6084;

    // 0x141c5f9fb: xor r15, r9
    r15 = v6672;

    // 0x141c5fa02: mov rcx, r15
    rcx = v6685;

    // 0x141c5fa09: mov rsi, r15
    rsi = v6685;

    // 0x141c5fa68: mov r8, r12
    r8 = v6084;

    // 0x141c5fa6b: xor r8, rdi
    r8 = v6812;

    // 0x141c5fa72: mov rcx, r8
    rcx = v6823;

    // 0x141c5fa79: mov r9, r8
    r9 = v6823;

    // 0x141c5fa8d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4933;

    // 0x141c5fab0: sete r12b
    r12 = t75;

    // 0x141c5fac2: mov r8, r14
    r8 = v6676;

    // 0x141c5fac5: xor r8, rdi
    r8 = v6909;

    // 0x141c5facc: mov rcx, r8
    rcx = v6920;

    // 0x141c5fad3: mov r9, r8
    r9 = v6920;

    // 0x141c5fadd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5009;

    // 0x141c5fae1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5300;

    // 0x141c5faf7: mov ecx, r12d
    rcx = t76;

    // 0x141c5fafa: and cl, r15b
    rcx = t77;

    // 0x141c5fb15: and cl, sil
    rcx = t77;

    // 0x141c5fb1b: or ecx, dword ptr [rbp - 0x40]
    rcx = t6;

    // 0x141c5fb1e: add rax, rdx
    rax = v6606;

    // 0x141c5fb31: sub rdx, rax
    rdx = v7058;

    // 0x141c5fb4d: sub rdx, rcx
    rdx = v7085;

    // 0x141c5fb5a: mov r9, qword ptr [rbp - 0x128]
    r9 = v3276;

    // 0x141c5fb61: mov rdi, r9
    rdi = v7097;

    // 0x141c5fb64: xor rdi, rbx
    rdi = t78;

    // 0x141c5fb67: imul rdi, rbx
    rdi = t79;

    // 0x141c5fb6b: mov rcx, rdi
    rcx = v7108;

    // 0x141c5fb6e: shr rcx, 0x3c
    rcx = t80;

    // 0x141c5fb72: mov r8, rdi
    r8 = v7108;

    // 0x141c5fb75: shr r8, 0x20
    r8 = t81;

    // 0x141c5fb79: shr r8, cl
    r8 = t82;

    // 0x141c5fb86: mov r15, r9
    r15 = v7097;

    // 0x141c5fb89: xor r15, r14
    r15 = t83;

    // 0x141c5fb8c: imul r15, r14
    r15 = t84;

    // 0x141c5fb90: mov rcx, r15
    rcx = v7148;

    // 0x141c5fb93: shr rcx, 0x3c
    rcx = t85;

    // 0x141c5fb97: mov r12, r15
    r12 = v7148;

    // 0x141c5fb9a: shr r12, 0x20
    r12 = t86;

    // 0x141c5fb9e: shr r12, cl
    r12 = t87;

    // 0x141c5fba1: xor r8, rdi
    r8 = t88;

    // 0x141c5fba4: imul r8, rbx
    r8 = t89;

    // 0x141c5fba8: xor r12, r15
    r12 = t90;

    // 0x141c5fbab: imul r12, r14
    r12 = t91;

    // 0x141c5fbc4: xor r12, r8
    r12 = t92;

    // 0x141c5fbd4: sete dl
    rdx = t93;

    // 0x141c5fbe4: mov r10, r9
    r10 = v7097;

    // 0x141c5fbe7: mov rbx, r9
    rbx = v7097;

    // 0x141c5fbea: xor rbx, rdi
    rbx = t94;

    // 0x141c5fbed: imul rbx, rdi
    rbx = t95;

    // 0x141c5fbf1: mov rcx, rbx
    rcx = v7272;

    // 0x141c5fbf4: shr rcx, 0x3c
    rcx = t96;

    // 0x141c5fbf8: mov r14, rbx
    r14 = v7272;

    // 0x141c5fbfb: shr r14, 0x20
    r14 = t97;

    // 0x141c5fbff: shr r14, cl
    r14 = t98;

    // 0x141c5fc0c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5089;

    // 0x141c5fc17: xor r14, rbx
    r14 = t99;

    // 0x141c5fc1a: imul r14, rdi
    r14 = t100;

    // 0x141c5fc1e: xor r14, r8
    r14 = t101;

    // 0x141c5fc2e: sete sil
    rsi = t102;

    // 0x141c5fc40: xor r10, rdi
    r10 = t103;

    // 0x141c5fc43: imul r10, rdi
    r10 = t104;

    // 0x141c5fc47: mov rcx, r10
    rcx = v7367;

    // 0x141c5fc4a: shr rcx, 0x3c
    rcx = t105;

    // 0x141c5fc4e: mov rbx, r10
    rbx = v7367;

    // 0x141c5fc51: shr rbx, 0x20
    rbx = t106;

    // 0x141c5fc55: shr rbx, cl
    rbx = t107;

    // 0x141c5fc58: xor rbx, r10
    rbx = t108;

    // 0x141c5fc5b: imul rbx, rdi
    rbx = t109;

    // 0x141c5fc5f: xor rbx, r8
    rbx = t110;

    // 0x141c5fc62: mov r8d, esi
    r8 = t111;

    // 0x141c5fc65: and r8b, dl
    r8 = t112;

    // 0x141c5fc75: sete sil
    rsi = t113;

    // 0x141c5fc87: mov r10, qword ptr [rbp - 0x58]
    r10 = v5456;

    // 0x141c5fc8b: xor r10, rdi
    r10 = v7440;

    // 0x141c5fc92: mov rcx, r10
    rcx = v7451;

    // 0x141c5fc99: mov r9, r10
    r9 = v7451;

    // 0x141c5fca0: shr r9, cl
    r9 = v7466;

    // 0x141c5fcad: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5181;

    // 0x141c5fcc6: imul rdx, qword ptr [rbp - 0x158]
    rdx = t114;

    // 0x141c5fcd2: shr rdx, 0x20
    rdx = t115;

    // 0x141c5fce0: mov rbx, rdx
    rbx = v7531;

    // 0x141c5fce3: xor rbx, rdi
    rbx = t116;

    // 0x141c5fce6: imul rbx, rdi
    rbx = t117;

    // 0x141c5fcea: mov rcx, rbx
    rcx = v7549;

    // 0x141c5fced: shr rcx, 0x3c
    rcx = t118;

    // 0x141c5fcf1: mov r10, rbx
    r10 = v7549;

    // 0x141c5fcf4: shr r10, 0x20
    r10 = t119;

    // 0x141c5fcf8: shr r10, cl
    r10 = t120;

    // 0x141c5fd09: xor r10, rbx
    r10 = t121;

    // 0x141c5fd0c: imul r10, rdi
    r10 = t122;

    // 0x141c5fd1a: mov r11, rdx
    r11 = v7531;

    // 0x141c5fd1d: xor r11, rdi
    r11 = t123;

    // 0x141c5fd20: imul r11, rdi
    r11 = t124;

    // 0x141c5fd24: mov rcx, r11
    rcx = v7618;

    // 0x141c5fd27: shr rcx, 0x3c
    rcx = t125;

    // 0x141c5fd2b: mov rbx, r11
    rbx = v7618;

    // 0x141c5fd2e: shr rbx, 0x20
    rbx = t126;

    // 0x141c5fd32: shr rbx, cl
    rbx = t127;

    // 0x141c5fd35: xor rbx, r11
    rbx = t128;

    // 0x141c5fd38: imul rbx, rdi
    rbx = t129;

    // 0x141c5fd3c: xor rbx, r10
    rbx = t130;

    // 0x141c5fd49: xor rdi, rbx
    rdi = t131;

    // 0x141c5fd56: mov r14, rdx
    r14 = v7531;

    // 0x141c5fd59: xor r14, rbx
    r14 = t132;

    // 0x141c5fd5c: imul r14, rbx
    r14 = t133;

    // 0x141c5fd60: mov rcx, r14
    rcx = v7685;

    // 0x141c5fd63: shr rcx, 0x3c
    rcx = t134;

    // 0x141c5fd67: mov r11, r14
    r11 = v7685;

    // 0x141c5fd6a: shr r11, 0x20
    r11 = t135;

    // 0x141c5fd6e: shr r11, cl
    r11 = t136;

    // 0x141c5fd71: xor r11, r14
    r11 = t137;

    // 0x141c5fd74: imul r11, rbx
    r11 = t138;

    // 0x141c5fd78: xor r11, r10
    r11 = t139;

    // 0x141c5fd85: mov r14, rdx
    r14 = v7531;

    // 0x141c5fd8f: xor r14, rbx
    r14 = t140;

    // 0x141c5fd92: imul r14, rbx
    r14 = t141;

    // 0x141c5fd96: mov rcx, r14
    rcx = v7754;

    // 0x141c5fd99: shr rcx, 0x3c
    rcx = t142;

    // 0x141c5fd9d: mov r15, r14
    r15 = v7754;

    // 0x141c5fda0: shr r15, 0x20
    r15 = t143;

    // 0x141c5fda4: shr r15, cl
    r15 = t144;

    // 0x141c5fdb1: xor r12, r11
    r12 = t145;

    // 0x141c5fdb4: or r12, rdi
    r12 = t146;

    // 0x141c5fdb7: xor r15, r14
    r15 = t147;

    // 0x141c5fdba: imul r15, rbx
    r15 = t148;

    // 0x141c5fdbe: xor r15, r10
    r15 = t149;

    // 0x141c5fdcb: xor r10, r15
    r10 = t150;

    // 0x141c5fdce: and r8b, sil
    r8 = t151;

    // 0x141c5fdd1: movzx r8d, r8b
    r8 = t152;

    // 0x141c5fdd5: or r8d, dword ptr [rbp - 0x10]
    r8 = t153;

    // 0x141c5fdd9: mov rsi, r13
    rsi = v6370;

    // 0x141c5fde3: mov rdi, r9
    rdi = v7578;

    // 0x141c5fde6: sub rdi, rax
    rdi = v7865;

    // 0x141c5fde9: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7068;

    // 0x141c5fdf0: sub rdi, r13
    rdi = v7867;

    // 0x141c5fdf3: sub rdi, qword ptr [rbp - 0x30]
    rdi = v7877;

    // 0x141c5fe08: or r10, r12
    r10 = t154;

    // 0x141c5fe0b: setne bl
    rbx = t155;

    // 0x141c5fe0e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7516;

    // 0x141c5fe12: mov r8, r9
    r8 = v7916;

    // 0x141c5fe15: shr r8, 0x3e
    r8 = t156;

    // 0x141c5fe19: mov r10, r9
    r10 = v7916;

    // 0x141c5fe1c: mov r12, r9
    r12 = v7916;

    // 0x141c5fe1f: shr r10, 0x34
    r10 = t157;

    // 0x141c5fe29: lea r15d, [rdx + r14]
    r15 = t158;

    // 0x141c5fe2d: and r15d, 0x3ff
    r15 = t159;

    // 0x141c5fe44: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5269;

    // 0x141c5fe56: setb r11b
    r11 = t160;

    // 0x141c5fe5a: mov r14, r12
    r14 = v7929;

    // 0x141c5fe5d: mov rdx, r12
    rdx = v7929;

    // 0x141c5fe60: shr r14, 0x2a
    r14 = t161;

    // 0x141c5fe64: add r14d, r11d
    r14 = t162;

    // 0x141c5fe74: sete r15b
    r15 = t163;

    // 0x141c5fe78: setne r12b
    r12 = t164;

    // 0x141c5fe7c: mov r14d, r15d
    r14 = t165;

    // 0x141c5fe7f: and r14d, r11d
    r14 = t166;

    // 0x141c5fe82: or r14d, r12d
    r14 = t167;

    // 0x141c5fe85: add r14d, r10d
    r14 = t168;

    // 0x141c5fe88: and r15b, r11b
    r15 = t169;

    // 0x141c5fe8b: or r12b, r15b
    r12 = t170;

    // 0x141c5fe95: setne r10b
    r10 = t171;

    // 0x141c5fe99: sete r11b
    r11 = t172;

    // 0x141c5fe9d: and r11b, r12b
    r11 = t173;

    // 0x141c5fea0: or r11b, r10b
    r11 = t174;

    // 0x141c5fea3: add r11b, r8b
    r11 = t175;

    // 0x141c5fea6: dec r11b
    r11 = t176;

    // 0x141c5fea9: and r11b, 2
    r11 = t177;

    // 0x141c5fead: shr r11b, 1
    r11 = t178;

    // 0x141c5feb0: mov r10, rdx
    r10 = v7987;

    // 0x141c5feb3: mov r14, rdx
    r14 = v7987;

    // 0x141c5feb6: shr r10, 0x3f
    r10 = t179;

    // 0x141c5feba: mov r8d, r10d
    r8 = t180;

    // 0x141c5febd: xor r8b, r11b
    r8 = t181;

    // 0x141c5fec0: and r8b, r10b
    r8 = t182;

    // 0x141c5fec3: xor r8b, r11b
    r8 = t183;

    // 0x141c5fec6: xor r8b, 1
    r8 = t184;

    // 0x141c5feca: and r8b, bl
    r8 = t185;

    // 0x141c5fecd: mov ebx, r10d
    rbx = t186;

    // 0x141c5fed0: xor bl, r8b
    rbx = t187;

    // 0x141c5fed3: and bl, r10b
    rbx = t188;

    // 0x141c5fed6: sub rdi, rcx
    rdi = v7885;

    // 0x141c5fee6: add rax, qword ptr [rbp - 0x168]
    rax = v3198;

    // 0x141c5feed: add rax, r13
    rax = v8210;

    // 0x141c5fef0: add rax, qword ptr [rbp - 0x30]
    rax = v8218;

    // 0x141c5fef4: add rax, rcx
    rax = v8226;

    // 0x141c5ff07: mov rax, qword ptr [rbp - 0x10]
    rax = v5847;

    // 0x141c5ff0d: movzx edx, bl
    rdx = t189;

    // 0x141c5ff20: add rcx, r10
    rcx = v8244;

    // 0x141c5ff2a: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3263;

    // 0x141c5ff31: mov ecx, edi
    rcx = t190;

    // 0x141c5ff33: and ecx, 0xe75fc75a
    rcx = t191;

    // 0x141c5ff39: add rcx, rcx
    rcx = t192;

    // 0x141c5ff46: add rax, rdi
    rax = t193;

    // 0x141c5ff49: mov rsi, rax
    rsi = v8343;

    // 0x141c5ff4c: sub rax, rcx
    rax = t194;

    // 0x141c5ff59: mov rcx, rdi
    rcx = v8320;

    // 0x141c5ff5c: and rcx, r10
    rcx = t195;

    // 0x141c5ff5f: and rsi, r10
    rsi = t196;

    // 0x141c5ff62: mov rdx, rdi
    rdx = v8320;

    // 0x141c5ff65: shr rdx, 0x22
    rdx = t197;

    // 0x141c5ff69: shr rdi, 0x21
    rdi = t198;

    // 0x141c5ff6d: and edi, 0x32f7f523
    rdi = t199;

    // 0x141c5ff76: adc edx, 0
    rdx = t200;

    // 0x141c5ff79: and rax, r10
    rax = t201;

    // 0x141c5ff7f: sbb edx, edi
    rdx = t202;

    // 0x141c5ff81: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5339;

    // 0x141c5ff88: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5362;

    // 0x141c5ff93: add edx, 0x197bfa91
    rdx = t203;

    // 0x141c5ff99: shl rdx, 0x22
    rdx = t204;

    // 0x141c5ff9d: or rdx, rax
    rdx = t205;

    // 0x141c5ffa0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6488;

    // 0x141c5ffc4: add r8, rdx
    r8 = v8475;

    // 0x141c5ffc7: sub rdi, rdx
    rdi = t206;

    // 0x141c5ffca: mov rcx, r14
    rcx = v8128;

    // 0x141c5ffcd: mov rdx, r14
    rdx = v8128;

    // 0x141c5ffd0: mov r12, qword ptr [rbp - 0x138]
    r12 = v3330;

    // 0x141c5ffd7: or rdx, r12
    rdx = t207;

    // 0x141c5ffda: lea rsi, [r14 + r12]
    rsi = t208;

    // 0x141c5ffde: mov r14, rsi
    r14 = v8529;

    // 0x141c5ffe1: sub rsi, rdx
    rsi = t209;

    // 0x141c5ffe4: mov rbx, rsi
    rbx = v8533;

    // 0x141c5ffe7: lea edx, [rcx + 1]
    rdx = t210;

    // 0x141c5ffea: lea r11, [rdx + rsi]
    r11 = t211;

    // 0x141c5ffee: and esi, edx
    rsi = t212;

    // 0x141c5fff0: mov r15, r11
    r15 = v8546;

    // 0x141c5fff3: sub r11, rsi
    r11 = t213;

    // 0x141c60000: mov rax, qword ptr [rbp - 0x190]
    rax = v3211;

    // 0x141c60007: imul rdx, rax
    rdx = t214;

    // 0x141c6000b: add rax, rdi
    rax = t215;

    // 0x141c60012: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6574;

    // 0x141c6001a: sub rdi, rsi
    rdi = v8508;

    // 0x141c6001d: mov rax, qword ptr [rbp - 0x150]
    rax = v3356;

    // 0x141c60024: lea r9, [rdi + rax]
    r9 = t216;

    // 0x141c6002d: add rsi, r9
    rsi = v8611;

    // 0x141c60030: add r8, rsi
    r8 = v8500;

    // 0x141c60033: add rdx, rdi
    rdx = t217;

    // 0x141c60036: sub rdx, r9
    rdx = v8631;

    // 0x141c6003e: add r8, rdx
    r8 = v8623;

    // 0x141c60041: mov r13, r12
    r13 = v8520;

    // 0x141c60044: and r12, r10
    r12 = t218;

    // 0x141c60047: and r14, r10
    r14 = t219;

    // 0x141c6004a: and rbx, r10
    rbx = t220;

    // 0x141c6004d: and r15, r10
    r15 = t221;

    // 0x141c60050: shr r13, 0x22
    r13 = t222;

    // 0x141c60054: mov r10, rcx
    r10 = v8516;

    // 0x141c60057: shr r10, 0x22
    r10 = t223;

    // 0x141c6005b: mov eax, r10d
    rax = t224;

    // 0x141c6005e: or eax, r13d
    rax = t225;

    // 0x141c60066: seta cl
    rcx = t226;

    // 0x141c6006f: seta r12b
    r12 = t227;

    // 0x141c6007d: and r11, r14
    r11 = t228;

    // 0x141c60083: adc r12d, eax
    r12 = t229;

    // 0x141c60086: add r10d, r13d
    r10 = t230;

    // 0x141c60093: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5586;

    // 0x141c6009a: lea rax, [rbx + rax]
    rax = v8793;

    // 0x141c6009e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6355;

    // 0x141c600a2: mov rax, qword ptr [rbx + rax]
    rax = v7970;

    // 0x141c600ad: adc r10d, ecx
    r10 = t231;

    // 0x141c600b0: sub r10d, r12d
    r10 = t232;

    // 0x141c600b3: shl r10, 0x22
    r10 = t233;

    // 0x141c600b7: add r10, r11
    r10 = t234;

    // 0x141c600ba: mov r11, qword ptr [rbp - 0x90]
    r11 = v7531;

    // 0x141c600c1: inc r11
    r11 = t235;

    // 0x141c600c4: mov rax, r11
    rax = v8849;

    // 0x141c600c7: shl rax, 0x20
    rax = t236;

    // 0x141c600cb: mov ecx, dword ptr [rbp - 0x50]
    rcx = t237;

    // 0x141c600ce: mov rbx, rax
    rbx = v8858;

    // 0x141c600d1: or rax, rcx
    rax = t238;

    // 0x141c600d4: add r10, rdi
    r10 = t239;

    // 0x141c600d7: sub r10, r9
    r10 = v8877;

    // 0x141c600da: sub r10, rdx
    r10 = v8885;

    // 0x141c600e2: add r8, r10
    r8 = v8651;

    // 0x141c600ef: and rbx, rcx
    rbx = t240;

    // 0x141c600f2: shr r11d, 2
    r11 = t241;

    // 0x141c600f6: and rax, r14
    rax = t242;

    // 0x141c600fc: adc r11d, 0
    r11 = t243;

    // 0x141c60100: shl r11, 0x22
    r11 = t244;

    // 0x141c60104: add r11, rax
    r11 = t245;

    // 0x141c60107: add r11, rdi
    r11 = t246;

    // 0x141c6010a: sub r11, r9
    r11 = v8969;

    // 0x141c6010d: mov rax, qword ptr [rbp - 0x30]
    rax = v8574;

    // 0x141c60111: sub rax, rsi
    rax = v8985;

    // 0x141c60114: sub r11, rdx
    r11 = v8977;

    // 0x141c60117: sub rax, rdx
    rax = v8987;

    // 0x141c6011a: sub r11, r10
    r11 = v8995;

    // 0x141c6011d: sub rax, r10
    rax = v9003;

    // 0x141c60125: add r8, r11
    r8 = v8905;

    // 0x141c60128: sub rax, r11
    rax = v9019;

    // 0x141c60130: add rax, r8
    rax = v9031;

    // 0x141c60141: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3237;

    // 0x141c60148: mov rax, r9
    rax = v9072;

    // 0x141c6015c: mov rax, r9
    rax = v9072;

    // 0x141c60163: add rdx, rax
    rdx = v9096;

    // 0x141c60166: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3224;

    // 0x141c60171: add r15, rdx
    r15 = v9100;

    // 0x141c6017a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3047;

    // 0x141c60189: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4271;

    // 0x141c60192: mov rax, qword ptr [rbp - 0x148]
    rax = v3072;

    // 0x141c601a2: or rdx, rax
    rdx = v9162;

    // 0x141c601a5: mov rdi, rdx
    rdi = v9169;

    // 0x141c601a8: mov rcx, rdx
    rcx = v9169;

    // 0x141c601c0: mov rsi, rdi
    rsi = v9191;

    // 0x141c601d1: mov rax, rdi
    rax = v9191;

    // 0x141c601d7: mov r12, rax
    r12 = v9207;

    // 0x141c601da: add rdx, rsi
    rdx = v9199;

    // 0x141c601dd: mov rsi, rcx
    rsi = v9178;

    // 0x141c601e4: mov r10, rsi
    r10 = v9224;

    // 0x141c601eb: add r10, rdx
    r10 = v9214;

    // 0x141c601ee: add r12, qword ptr [rbp - 0x18]
    r12 = v9076;

    // 0x141c60204: or eax, dword ptr [rbp - 0x78]
    rax = t2;

    // 0x141c60216: or ecx, eax
    rcx = t247;

    // 0x141c60224: mov rax, r9
    rax = v9072;

    // 0x141c6022a: mov rbx, rax
    rbx = v9313;

    // 0x141c6023b: add rdx, rax
    rdx = v9322;

    // 0x141c60242: add r15, rdx
    r15 = v9326;

    // 0x141c60253: mov rax, rdi
    rax = v9191;

    // 0x141c60259: mov rdi, rax
    rdi = v9354;

    // 0x141c6025c: add rdx, r13
    rdx = v9346;

    // 0x141c60263: add rsi, rdx
    rsi = v9361;

    // 0x141c60266: add rbx, rax
    rbx = v9354;

    // 0x141c60278: add r12, rbx
    r12 = v9412;

    // 0x141c60282: mov rax, r9
    rax = v9072;

    // 0x141c60292: mov r9, rax
    r9 = v9440;

    // 0x141c60295: add rdx, r11
    rdx = v9432;

    // 0x141c60298: mov rax, r14
    rax = v9108;

    // 0x141c6029f: add rax, rdx
    rax = v9447;

    // 0x141c602a2: add r9, rdi
    r9 = v9359;

    // 0x141c602a8: sub r9, rbx
    r9 = v9469;

    // 0x141c602ab: sbb rax, r15
    rax = v9477;

    // 0x141c602ae: mov rcx, rax
    rcx = v9493;

    // 0x141c602bb: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6005;

    // 0x141c602c2: mov rsi, qword ptr [rbp - 0x180]
    rsi = v6130;

    // 0x141c602d9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5744;

    // 0x141c602e2: mov al, byte ptr [rbp - 2]
    rax = t248;

    // 0x141c602e5: and al, byte ptr [rbp - 3]
    rax = t249;

    // 0x141c602e8: and al, byte ptr [rbp - 4]
    rax = t250;

    // 0x141c602eb: movzx ebx, al
    rbx = t251;

    // 0x141c602ee: or ebx, edx
    rbx = t252;

    // 0x141c602f0: mov rax, qword ptr [rbp - 0x120]
    rax = v3015;

    // 0x141c60308: mov r14, qword ptr [rbp - 0x40]
    r14 = v7208;

    // 0x141c6030c: or rbx, r14
    rbx = v9602;

    // 0x141c6030f: mov rax, rbx
    rax = v9604;

    // 0x141c60312: or rax, rdx
    rax = v9584;

    // 0x141c60320: mov r9, rax
    r9 = v9635;

    // 0x141c60323: or rdx, rcx
    rdx = v9631;

    // 0x141c60326: add r9, r12
    r9 = v9416;

    // 0x141c6032c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3250;

    // 0x141c60333: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3509;

    // 0x141c6033a: sub rdi, rcx
    rdi = t253;

    // 0x141c6034c: imul rsi, rcx
    rsi = t254;

    // 0x141c60350: sub rsi, rdi
    rsi = v9683;

    // 0x141c60358: add rsi, rdi
    rsi = v9677;

    // 0x141c6035b: add rcx, rsi
    rcx = v9665;

    // 0x141c60361: mov rax, qword ptr [rbp - 0x38]
    rax = v7847;

    // 0x141c60365: mov rdi, r14
    rdi = v9602;

    // 0x141c60368: or rax, r14
    rax = v9602;

    // 0x141c60372: mov r8, qword ptr [rbp - 0x10]
    r8 = v8279;

    // 0x141c60376: or r8, rax
    r8 = v9727;

    // 0x141c60381: add rsi, rcx
    rsi = v9707;

    // 0x141c60384: mov r14, qword ptr [rbp - 0x50]
    r14 = v7516;

    // 0x141c60388: mov r10, r14
    r10 = v9777;

    // 0x141c6038b: shr r10, 0x11
    r10 = t255;

    // 0x141c60399: and r10, rax
    r10 = t256;

    // 0x141c6039c: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v2821;

    // 0x141c603a3: mov rax, qword ptr [rbp - 0x58]
    rax = v5456;

    // 0x141c603b2: add rcx, rax
    rcx = v9797;

    // 0x141c603cb: mov r11, r8
    r11 = v9836;

    // 0x141c603db: mov rax, qword ptr [rbp - 0x90]
    rax = v7531;

    // 0x141c603e2: shl eax, 0xf
    rax = t257;

    // 0x141c603e5: or r10, rax
    r10 = t258;

    // 0x141c603e8: lea r15, [r10 + r8]
    r15 = v9861;

    // 0x141c603ec: and r15, r12
    r15 = t259;

    // 0x141c603ef: lea rdi, [r8 + r10]
    rdi = v9861;

    // 0x141c603f3: add rdi, 0x10
    rdi = t260;

    // 0x141c60401: seta r12b
    r12 = t261;

    // 0x141c6040f: and rdi, r11
    rdi = t262;

    // 0x141c60416: adc r12d, r8d
    r12 = t263;

    // 0x141c60419: mov r8, r14
    r8 = v9777;

    // 0x141c6041c: shr r8, 0x33
    r8 = t264;

    // 0x141c60423: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2971;

    // 0x141c6042a: mov rax, qword ptr [rbp - 0xb8]
    rax = v8301;

    // 0x141c60434: mov rax, qword ptr [rbp - 0x30]
    rax = v9051;

    // 0x141c60448: adc r8d, 0
    r8 = t265;

    // 0x141c6044c: add r8d, r12d
    r8 = t266;

    // 0x141c6044f: shl r8, 0x22
    r8 = t267;

    // 0x141c60453: sub rdi, rcx
    rdi = t268;

    // 0x141c60456: add rdi, r8
    rdi = t269;

    // 0x141c60459: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7847;

    // 0x141c60461: add rcx, rdi
    rcx = v9824;

    // 0x141c60464: add rdi, qword ptr [rbp - 0x58]
    rdi = v9809;

    // 0x141c6046b: mov r11, qword ptr [rbp - 0x10]
    r11 = v8279;

    // 0x141c60473: add rdi, rcx
    rdi = v10062;

    // 0x141c6047a: mov rax, qword ptr [rbp - 0x68]
    rax = v2797;

    // 0x141c60483: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3263;

    // 0x141c6048a: add eax, ecx
    rax = t270;

    // 0x141c6048c: add eax, 0x72c924bd
    rax = t271;

    // 0x141c6049b: imul rdx, rax
    rdx = t272;

    // 0x141c604a9: imul r8, rax
    r8 = t273;

    // 0x141c604ad: add r8, rcx
    r8 = t274;

    // 0x141c604b0: mov r12, qword ptr [rbp - 0x40]
    r12 = v7208;

    // 0x141c604b4: mov rdi, r12
    rdi = v10160;

    // 0x141c604b7: mov r9, qword ptr [rbp - 0x148]
    r9 = v3072;

    // 0x141c604be: or rdi, r9
    rdi = v10164;

    // 0x141c604ce: mov rax, rsi
    rax = v10056;

    // 0x141c604d1: or rax, qword ptr [rbp - 0x28]
    rax = v7040;

    // 0x141c604d5: or rdi, rax
    rdi = v10166;

    // 0x141c604d8: mov rsi, rdi
    rsi = v10202;

    // 0x141c604db: or rsi, r10
    rsi = v10209;

    // 0x141c604de: or rsi, r11
    rsi = v10211;

    // 0x141c604e1: mov rcx, r11
    rcx = v10086;

    // 0x141c604e4: mov r14, qword ptr [rbp - 0x20]
    r14 = v6767;

    // 0x141c604e8: or rsi, r14
    rsi = v10218;

    // 0x141c604eb: imul r8, rsi
    r8 = v10152;

    // 0x141c604ef: add r8, rdx
    r8 = t275;

    // 0x141c604f6: mov r10, r15
    r10 = v9954;

    // 0x141c60503: mov r8, qword ptr [rbp - 0x128]
    r8 = v3276;

    // 0x141c6050a: imul rdx, r8
    rdx = t276;

    // 0x141c60512: sub r8, r11
    r8 = v10263;

    // 0x141c60515: mov r15, qword ptr [rbp - 0x80]
    r15 = v6488;

    // 0x141c6051d: sub rdx, r11
    rdx = v10265;

    // 0x141c60520: add r11, r15
    r11 = v10281;

    // 0x141c60523: sub rdx, r15
    rdx = v10285;

    // 0x141c60526: sub r8, r15
    r8 = v10271;

    // 0x141c6052e: add r11, rdx
    r11 = v10317;

    // 0x141c60531: sub r8, rdx
    r8 = v10309;

    // 0x141c60534: or rax, r12
    rax = v10160;

    // 0x141c60537: or rax, rcx
    rax = v10225;

    // 0x141c6053a: or rax, r14
    rax = v10227;

    // 0x141c60541: add rax, r11
    rax = v10321;

    // 0x141c6054e: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v3317;

    // 0x141c6055d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3304;

    // 0x141c6056e: or rbx, r9
    rbx = v10164;

    // 0x141c60571: mov rcx, r9
    rcx = v10164;

    // 0x141c60574: mov r15, qword ptr [rbp - 0x1c0]
    r15 = v4058;

    // 0x141c6057e: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4288;

    // 0x141c60588: mov rax, qword ptr [rbp - 0xd8]
    rax = v9584;

    // 0x141c6058f: or rax, qword ptr [rbp - 0x18]
    rax = v9302;

    // 0x141c60593: or rax, rbx
    rax = v10427;

    // 0x141c60596: imul rdx, rax
    rdx = v10388;

    // 0x141c6059a: mov rbx, rdx
    rbx = v10450;

    // 0x141c6059d: mul r14
    rax = v10376;

    // 0x141c605a0: add rdx, rbx
    rdx = v10454;

    // 0x141c605b7: mov r14, r10
    r14 = v10259;

    // 0x141c605c0: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8801;

    // 0x141c605c7: mov rax, qword ptr [rbp - 0x138]
    rax = v3330;

    // 0x141c605ce: sub rax, rbx
    rax = v10525;

    // 0x141c605d1: mov r11, qword ptr [rbp - 0x10]
    r11 = v8279;

    // 0x141c605d5: or rdi, r11
    rdi = v10516;

    // 0x141c605d8: imul rdi, rax
    rdi = v10527;

    // 0x141c605dc: add rdi, rbx
    rdi = v10544;

    // 0x141c605e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3343;

    // 0x141c605ea: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7970;

    // 0x141c605f1: sub rdi, rdx
    rdi = v10569;

    // 0x141c605f4: mov r10, qword ptr [rbp - 0x20]
    r10 = v6767;

    // 0x141c60618: add rdx, rdi
    rdx = v10581;

    // 0x141c6061b: sub rax, rdi
    rax = v10587;

    // 0x141c6061e: sub r8, rdi
    r8 = v10593;

    // 0x141c60621: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7040;

    // 0x141c60629: add rdx, rax
    rdx = v10623;

    // 0x141c6062c: sub r8, rax
    r8 = v10613;

    // 0x141c6062f: mov r9, qword ptr [rbp - 0x70]
    r9 = v9747;

    // 0x141c60637: add r8, rdx
    r8 = v10627;

    // 0x141c6064b: imul rax, rsi
    rax = v10668;

    // 0x141c6065c: imul rdx, qword ptr [rbp - 0x150]
    rdx = v3356;

    // 0x141c60675: imul rax, rsi
    rax = v10699;

    // 0x141c60686: imul rdx, qword ptr [rbp - 0x1e8]
    rdx = v3369;

    // 0x141c60695: mov rax, qword ptr [rbp - 0x140]
    rax = v3382;

    // 0x141c606a4: add r13, rax
    r13 = v10730;

    // 0x141c606ae: mov rax, rdi
    rax = v10621;

    // 0x141c606b1: or rax, rcx
    rax = v10414;

    // 0x141c606b4: or rax, qword ptr [rbp - 0x58]
    rax = v10761;

    // 0x141c606c6: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v3395;

    // 0x141c606cd: imul r9, rcx
    r9 = t277;

    // 0x141c606d1: or rax, r10
    rax = v10768;

    // 0x141c606d4: imul rax, rcx
    rax = v10779;

    // 0x141c606e2: mov rdx, rax
    rdx = v10792;

    // 0x141c606e5: imul rdx, rdi
    rdx = t278;

    // 0x141c606e9: add rdx, r9
    rdx = t279;

    // 0x141c606ec: imul rax, r8
    rax = t280;

    // 0x141c606f4: imul r8, rcx
    r8 = t281;

    // 0x141c606f8: add r8, rax
    r8 = t282;

    // 0x141c606fb: add rbx, r8
    rbx = v10822;

    // 0x141c6070c: add r9, r8
    r9 = t283;

    // 0x141c6070f: mov r10, rbx
    r10 = v10830;

    // 0x141c60717: sub r9, r10
    r9 = v10847;

    // 0x141c60724: add r8, r9
    r8 = t284;

    // 0x141c60727: imul rcx, rdi
    rcx = t285;

    // 0x141c6072b: mov rdi, r10
    rdi = v10857;

    // 0x141c6072e: sub rax, r10
    rax = v10812;

    // 0x141c60731: add rax, rcx
    rax = t286;

    // 0x141c60734: add rdi, rdx
    rdi = v10804;

    // 0x141c6073c: sub rax, r8
    rax = v10893;

    // 0x141c6073f: add rdi, r8
    rdi = v10901;

    // 0x141c60746: add rdi, rax
    rdi = v10921;

    // 0x141c6075a: imul rax, rsi
    rax = v10952;

    // 0x141c60775: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3434;

    // 0x141c6077c: mov r8, r10
    r8 = v10970;

    // 0x141c6078d: mov rax, r10
    rax = v10970;

    // 0x141c60797: add rdx, r8
    rdx = v10974;

    // 0x141c6079a: mov r14, qword ptr [rbp - 0x200]
    r14 = v3421;

    // 0x141c607a5: add r12, rdx
    r12 = v10998;

    // 0x141c607a8: mov r15, qword ptr [rbp - 0x88]
    r15 = v9169;

    // 0x141c607af: mov r11, r15
    r11 = v11020;

    // 0x141c607c0: mov r8, r11
    r8 = v11024;

    // 0x141c607d1: mov rax, r11
    rax = v11024;

    // 0x141c607d7: mov r9, rax
    r9 = v11040;

    // 0x141c607da: add rdx, r8
    rdx = v11032;

    // 0x141c607e1: mov r8, r15
    r8 = v11055;

    // 0x141c607e8: add r8, rdx
    r8 = v11047;

    // 0x141c607eb: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v3408;

    // 0x141c607f3: add r9, qword ptr [rbp - 0x48]
    r9 = v10982;

    // 0x141c60812: mov rax, r10
    rax = v10970;

    // 0x141c60815: mov r13, r10
    r13 = v10970;

    // 0x141c6081b: mov r10, rax
    r10 = v11105;

    // 0x141c6081e: add rdx, rcx
    rdx = v11095;

    // 0x141c60825: add r12, rdx
    r12 = v11112;

    // 0x141c60836: mov rax, r11
    rax = v11024;

    // 0x141c6083c: mov r11, rax
    r11 = v11140;

    // 0x141c6083f: add rdx, rdi
    rdx = v11132;

    // 0x141c60846: add r15, rdx
    r15 = v11147;

    // 0x141c60849: add r10, rax
    r10 = v11140;

    // 0x141c6084f: mov rax, qword ptr [rbp - 0x18]
    rax = v9302;

    // 0x141c6085b: add r9, r10
    r9 = v11189;

    // 0x141c60865: mov rax, r13
    rax = v11103;

    // 0x141c60875: mov rdi, rax
    rdi = v11217;

    // 0x141c60878: add rdx, rbx
    rdx = v11209;

    // 0x141c6087f: add r14, rdx
    r14 = v11224;

    // 0x141c60882: add rdi, r11
    rdi = v11145;

    // 0x141c60888: sub rdi, r10
    rdi = v11244;

    // 0x141c6088b: sbb r14, r12
    r14 = v11252;

    // 0x141c6088e: mov rax, qword ptr [rbp - 0x78]
    rax = v9613;

    // 0x141c60899: or rdx, r14
    rdx = v11278;

    // 0x141c6089c: add rax, r9
    rax = v11193;

    // 0x141c608a2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2971;

    // 0x141c608be: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3408;

    // 0x141c608c5: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3447;

    // 0x141c608cc: sub rsi, rdx
    rsi = t287;

    // 0x141c608cf: mov rax, qword ptr [rbp - 0x60]
    rax = v6574;

    // 0x141c608d7: add rdx, rax
    rdx = v11345;

    // 0x141c608e8: sub rcx, rdx
    rcx = t288;

    // 0x141c608f5: add r10, rcx
    r10 = t289;

    // 0x141c608fd: add rax, r10
    rax = v11398;

    // 0x141c60900: mov rcx, rsi
    rcx = v11349;

    // 0x141c60903: sub rcx, rax
    rcx = v11410;

    // 0x141c6090b: mov rax, qword ptr [rbp - 0x50]
    rax = v7516;

    // 0x141c6090f: sub rax, rdx
    rax = t290;

    // 0x141c60912: sub rax, rcx
    rax = v11426;

    // 0x141c60915: sub rax, r10
    rax = v11434;

    // 0x141c6091d: add r10, rdx
    r10 = v11363;

    // 0x141c60920: add r10, rcx
    r10 = v11454;

    // 0x141c60923: add r10, rax
    r10 = v11462;

    // 0x141c60930: mov rax, qword ptr [rbp - 0x208]
    rax = v3473;

    // 0x141c60937: mov rcx, rax
    rcx = v11480;

    // 0x141c60948: mov r15, rax
    r15 = v11480;

    // 0x141c6094e: mov r9, rax
    r9 = v11492;

    // 0x141c60951: add rdx, rcx
    rdx = v11484;

    // 0x141c60954: mov r14, qword ptr [rbp - 0x160]
    r14 = v3460;

    // 0x141c6095f: add r8, rdx
    r8 = v11499;

    // 0x141c60962: mov r12, qword ptr [rbp - 0x88]
    r12 = v9169;

    // 0x141c60969: mov r11, r12
    r11 = v11521;

    // 0x141c6097a: mov rcx, r12
    rcx = v11525;

    // 0x141c6098b: mov rax, r12
    rax = v11525;

    // 0x141c60991: mov rdi, rax
    rdi = v11541;

    // 0x141c60994: add rdx, rcx
    rdx = v11533;

    // 0x141c6099b: mov rcx, r11
    rcx = v11556;

    // 0x141c609a2: add rcx, rdx
    rcx = v11548;

    // 0x141c609a5: add rdi, r9
    rdi = v11497;

    // 0x141c609b5: mov r13, r15
    r13 = v11490;

    // 0x141c609c6: mov rax, r13
    rax = v11592;

    // 0x141c609cc: mov r9, rax
    r9 = v11602;

    // 0x141c609cf: add rdx, r8
    rdx = v11594;

    // 0x141c609d6: add r15, rdx
    r15 = v11609;

    // 0x141c609e7: mov rax, r12
    rax = v11525;

    // 0x141c609ed: mov r8, rax
    r8 = v11637;

    // 0x141c609f0: add rdx, rsi
    rdx = v11629;

    // 0x141c609f7: add r11, rdx
    r11 = v11644;

    // 0x141c609fa: add r9, rax
    r9 = v11637;

    // 0x141c60a00: mov rax, qword ptr [rbp - 0x18]
    rax = v9302;

    // 0x141c60a0c: add rdi, r9
    rdi = v11686;

    // 0x141c60a16: mov rax, r13
    rax = v11592;

    // 0x141c60a26: mov rsi, rax
    rsi = v11714;

    // 0x141c60a29: add rdx, rbx
    rdx = v11706;

    // 0x141c60a2c: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3460;

    // 0x141c60a37: add rbx, rdx
    rbx = v11721;

    // 0x141c60a3a: add rsi, r8
    rsi = v11642;

    // 0x141c60a40: sub rsi, r9
    rsi = v11743;

    // 0x141c60a43: sbb rbx, r15
    rbx = v11751;

    // 0x141c60a46: mov rax, qword ptr [rbp - 0x78]
    rax = v9613;

    // 0x141c60a51: or rdx, rbx
    rdx = v11777;

    // 0x141c60a54: add rax, rdi
    rax = v11690;

    // 0x141c60a5a: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2971;

    // 0x141c60a87: mov r9, qword ptr [rbp - 0x168]
    r9 = v3198;

    // 0x141c60a8e: mov rdi, qword ptr [rbp - 0x198]
    rdi = v6372;

    // 0x141c60aa6: mov r11, qword ptr [rbp - 0x60]
    r11 = v6574;

    // 0x141c60aae: add rdi, rax
    rdi = v11855;

    // 0x141c60abe: mov r8, rdi
    r8 = v11875;

    // 0x141c60ac1: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3291;

    // 0x141c60ac8: mov rdi, r10
    rdi = v11895;

    // 0x141c60ace: mov r8, rdi
    r8 = v11899;

    // 0x141c60ad7: mov r15, qword ptr [rbp - 0x28]
    r15 = v7040;

    // 0x141c60adf: sub r8, rdx
    r8 = v11917;

    // 0x141c60aef: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9727;

    // 0x141c60afa: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7578;

    // 0x141c60b04: sub rdi, rdx
    rdi = v11957;

    // 0x141c60b07: sub rdi, rsi
    rdi = v11965;

    // 0x141c60b17: add rax, rcx
    rax = v11857;

    // 0x141c60b1a: add rax, rdx
    rax = v11991;

    // 0x141c60b1d: add rax, rsi
    rax = v11999;

    // 0x141c60b2d: mov r13, qword ptr [rbp - 0x10]
    r13 = v8279;

    // 0x141c60b35: add rcx, r8
    rcx = v12017;

    // 0x141c60b4a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6488;

    // 0x141c60b52: add rax, r10
    rax = v11895;

    // 0x141c60b6b: mov rsi, rbx
    rsi = v11955;

    // 0x141c60b71: sub rsi, rdx
    rsi = v12084;

    // 0x141c60b90: add rsi, rdx
    rsi = v12114;

    // 0x141c60b93: add rsi, rcx
    rsi = v12116;

    // 0x141c60bdd: add rdx, rcx
    rdx = v12183;

    // 0x141c60be4: sub rcx, rdx
    rcx = v12179;

    // 0x141c60bf1: add rsi, rcx
    rsi = v12205;

    // 0x141c60bf9: sub rcx, rsi
    rcx = v12197;

    // 0x141c60c06: add rdi, rcx
    rdi = v12227;

    // 0x141c60c0d: sub rcx, rdi
    rcx = v12219;

    // 0x141c60c1a: add r8, rcx
    r8 = v12249;

    // 0x141c60c21: sub rcx, r8
    rcx = v12241;

    // 0x141c60c2e: add r9, rcx
    r9 = v12271;

    // 0x141c60c35: add rax, rdx
    rax = v12058;

    // 0x141c60c38: add rax, rsi
    rax = v12285;

    // 0x141c60c3b: add rax, rdi
    rax = v12293;

    // 0x141c60c3e: add rax, r8
    rax = v12301;

    // 0x141c60c41: add rax, r9
    rax = v12309;

    // 0x141c60c5c: pop rbp
    rbp = v2057;

    // 0x1403cd874: mov rsp, r12
    rsp = v11809;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9969;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9769;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10092;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10240;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10362;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10548;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10649;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10684;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10715;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10740;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10933;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11073;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v12369;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v12369;

    // 0x14008fb6e: imul r9, r8
    r9 = t291;

    // 0x14008fb72: mov r10, r9
    r10 = v12485;

    // 0x14008fb75: shr r10, 0x20
    r10 = t292;

    // 0x14008fb79: mov rcx, r9
    rcx = v12485;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t293;

    // 0x14008fb80: shr r10, cl
    r10 = t294;

    // 0x14008fb83: xor r10, r9
    r10 = t295;

    // 0x14008fb86: imul r10, r8
    r10 = t296;

    // 0x14008fb8a: xor r10, rax
    r10 = t297;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t298;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t299;

    // 0x14008fbb1: xor rcx, rax
    rcx = t300;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t301;

    // 0x14008fbc1: imul rax, r10
    rax = t302;

    // 0x14008fbcc: sub rdx, rax
    rdx = t303;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403bb120: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d2a5e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d2a5fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c5ed17: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c5ed27: mov r14d, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t388;

    // 0x141c5ed58: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x141c5ed72: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint64_t*)0x7fff001fec60 = v2821;

    // 0x141c5ed80: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x141c5eda7: shr eax, 0x1f
    *(bytes<0>*)<sym> = t389;

    // 0x141c5edaa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v2953;

    // 0x141c5edcb: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x74;
    *(uint8_t*)0x7fff001fedce = 0xcb;
    *(uint8_t*)0x7fff001fedcd = 0x48;
    *(uint8_t*)0x7fff001fedcc = 0xc6;
    *(uint8_t*)0x7fff001fedcb = 0x6a;
    *(uint8_t*)0x7fff001fedca = 0x2b;
    *(uint8_t*)0x7fff001fedc9 = 0x53;
    *(uint64_t*)0x7fff001fedc8 = v2797;

    // 0x141c5edcf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x91e952ef36958764;

    // 0x141c5edd9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3015;

    // 0x141c5edec: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4b777a7f799aca0;

    // 0x141c5edf3: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3047;

    // 0x141c5ee04: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4b777a7f799ac9f;

    // 0x141c5ee10: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3072;

    // 0x141c5ee2e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3085;

    // 0x141c5ee38: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x4;

    // 0x141c5ee49: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5ee4f: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2971;

    // 0x141c5ee66: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x7;
    *(uint8_t*)0x7fff001fecce = 0x52;
    *(uint8_t*)0x7fff001feccd = 0xf2;
    *(uint8_t*)0x7fff001feccc = 0x54;
    *(uint8_t*)0x7fff001feccb = 0xef;
    *(uint8_t*)0x7fff001fecca = 0x1e;
    *(uint8_t*)0x7fff001fecc9 = 0xd7;
    *(uint64_t*)0x7fff001fecc8 = v3198;

    // 0x141c5ee71: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t397;
    *(uint8_t*)0x7fff001feca6 = t398;
    *(uint8_t*)0x7fff001feca5 = t399;
    *(uint8_t*)0x7fff001feca4 = t400;
    *(uint8_t*)0x7fff001feca3 = t401;
    *(uint8_t*)0x7fff001feca2 = t402;
    *(uint8_t*)0x7fff001feca1 = t403;
    *(uint64_t*)0x7fff001feca0 = v3211;

    // 0x141c5ee7c: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3224;

    // 0x141c5ee87: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3237;

    // 0x141c5ee92: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t404;
    *(uint8_t*)0x7fff001fec6e = t405;
    *(uint8_t*)0x7fff001fec6d = t406;
    *(uint8_t*)0x7fff001fec6c = t407;
    *(uint8_t*)0x7fff001fec6b = t408;
    *(uint8_t*)0x7fff001fec6a = t409;
    *(uint8_t*)0x7fff001fec69 = t410;
    *(uint64_t*)0x7fff001fec68 = v3250;

    // 0x141c5ee9d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t411;
    *(uint8_t*)0x7fff001fed06 = t412;
    *(uint8_t*)0x7fff001fed05 = t413;
    *(uint8_t*)0x7fff001fed04 = t414;
    *(uint8_t*)0x7fff001fed03 = t415;
    *(uint8_t*)0x7fff001fed02 = t416;
    *(uint8_t*)0x7fff001fed01 = t417;
    *(uint64_t*)0x7fff001fed00 = v3263;

    // 0x141c5eeab: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t418;
    *(uint8_t*)0x7fff001fed0e = t419;
    *(uint8_t*)0x7fff001fed0d = t420;
    *(uint8_t*)0x7fff001fed0c = t421;
    *(uint8_t*)0x7fff001fed0b = t422;
    *(uint8_t*)0x7fff001fed0a = t423;
    *(uint8_t*)0x7fff001fed09 = t424;
    *(uint64_t*)0x7fff001fed08 = v3276;

    // 0x141c5eec0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3291;

    // 0x141c5eece: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3304;

    // 0x141c5eedc: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3317;

    // 0x141c5eeea: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t425;
    *(uint8_t*)0x7fff001fecfe = t426;
    *(uint8_t*)0x7fff001fecfd = t427;
    *(uint8_t*)0x7fff001fecfc = t428;
    *(uint8_t*)0x7fff001fecfb = t429;
    *(uint8_t*)0x7fff001fecfa = t430;
    *(uint8_t*)0x7fff001fecf9 = t431;
    *(uint64_t*)0x7fff001fecf8 = v3330;

    // 0x141c5eef8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3343;

    // 0x141c5ef03: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t432;
    *(uint8_t*)0x7fff001fece6 = t433;
    *(uint8_t*)0x7fff001fece5 = t434;
    *(uint8_t*)0x7fff001fece4 = t435;
    *(uint8_t*)0x7fff001fece3 = t436;
    *(uint8_t*)0x7fff001fece2 = t437;
    *(uint8_t*)0x7fff001fece1 = t438;
    *(uint64_t*)0x7fff001fece0 = v3356;

    // 0x141c5ef11: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t439;
    *(uint8_t*)0x7fff001fec4e = t440;
    *(uint8_t*)0x7fff001fec4d = t441;
    *(uint8_t*)0x7fff001fec4c = t442;
    *(uint8_t*)0x7fff001fec4b = t443;
    *(uint8_t*)0x7fff001fec4a = t444;
    *(uint8_t*)0x7fff001fec49 = t445;
    *(uint64_t*)0x7fff001fec48 = v3369;

    // 0x141c5ef1f: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3382;

    // 0x141c5ef2d: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t446;
    *(uint8_t*)0x7fff001fec46 = t447;
    *(uint8_t*)0x7fff001fec45 = t448;
    *(uint8_t*)0x7fff001fec44 = t449;
    *(uint8_t*)0x7fff001fec43 = t450;
    *(uint8_t*)0x7fff001fec42 = t451;
    *(uint8_t*)0x7fff001fec41 = t452;
    *(uint64_t*)0x7fff001fec40 = v3395;

    // 0x141c5ef3b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t453;
    *(uint8_t*)0x7fff001fed8e = t454;
    *(uint8_t*)0x7fff001fed8d = t455;
    *(uint8_t*)0x7fff001fed8c = t456;
    *(uint8_t*)0x7fff001fed8b = t457;
    *(uint8_t*)0x7fff001fed8a = t458;
    *(uint8_t*)0x7fff001fed89 = t459;
    *(uint64_t*)0x7fff001fed88 = v3408;

    // 0x141c5ef49: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3421;

    // 0x141c5ef57: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3434;

    // 0x141c5ef65: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t460;
    *(uint8_t*)0x7fff001fecde = t461;
    *(uint8_t*)0x7fff001fecdd = t462;
    *(uint8_t*)0x7fff001fecdc = t463;
    *(uint8_t*)0x7fff001fecdb = t464;
    *(uint8_t*)0x7fff001fecda = t465;
    *(uint8_t*)0x7fff001fecd9 = t466;
    *(uint64_t*)0x7fff001fecd8 = v3447;

    // 0x141c5ef73: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3460;

    // 0x141c5ef81: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3473;

    // 0x141c5f008: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3509;

    // 0x141c5f060: mov dword ptr [rbp - 0xf4], ebx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x141c5f09f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5f0aa: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x1;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x141c5f0b4: or edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t467;

    // 0x141c5f0bb: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v3841;

    // 0x141c5f16a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb7082f2d8be07ae2;

    // 0x141c5f174: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4058;

    // 0x141c5f18f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3941;

    // 0x141c5f1b5: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4039;

    // 0x141c5f1ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x23a8b45c980a22c5;

    // 0x141c5f1d1: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141c5f215: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x36e7cdcdc0507f7c;

    // 0x141c5f21c: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4271;

    // 0x141c5f22e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4288;

    // 0x141c5f348: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4432;

    // 0x141c5f354: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4348;

    // 0x141c5f35e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3289;

    // 0x141c5f3cb: mov dword ptr [r10 + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0x56d99400;

    // 0x141c5f3e7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4831;

    // 0x141c5f433: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v4933;

    // 0x141c5f47c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v5009;

    // 0x141c5f4b5: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t489;
    *(uint8_t*)0x7fff001feda6 = t490;
    *(uint8_t*)0x7fff001feda5 = t491;
    *(uint8_t*)0x7fff001feda4 = t492;
    *(uint8_t*)0x7fff001feda3 = t493;
    *(uint8_t*)0x7fff001feda2 = t494;
    *(uint8_t*)0x7fff001feda1 = t495;
    *(uint64_t*)0x7fff001feda0 = v5089;

    // 0x141c5f4f7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v5181;

    // 0x141c5f53f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t503;
    *(uint8_t*)0x7fff001fed6e = t504;
    *(uint8_t*)0x7fff001fed6d = t505;
    *(uint8_t*)0x7fff001fed6c = t506;
    *(uint8_t*)0x7fff001fed6b = t507;
    *(uint8_t*)0x7fff001fed6a = t508;
    *(uint8_t*)0x7fff001fed69 = t509;
    *(uint64_t*)0x7fff001fed68 = v5269;

    // 0x141c5f551: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t510;
    *(uint8_t*)0x7fff001fed76 = t511;
    *(uint8_t*)0x7fff001fed75 = t512;
    *(uint8_t*)0x7fff001fed74 = t513;
    *(uint8_t*)0x7fff001fed73 = t514;
    *(uint8_t*)0x7fff001fed72 = t515;
    *(uint8_t*)0x7fff001fed71 = t516;
    *(uint64_t*)0x7fff001fed70 = v5300;

    // 0x141c5f56d: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t517;
    *(uint8_t*)0x7fff001fecbe = t518;
    *(uint8_t*)0x7fff001fecbd = t519;
    *(uint8_t*)0x7fff001fecbc = t520;
    *(uint8_t*)0x7fff001fecbb = t521;
    *(uint8_t*)0x7fff001fecba = t522;
    *(uint8_t*)0x7fff001fecb9 = t523;
    *(uint64_t*)0x7fff001fecb8 = v5339;

    // 0x141c5f57a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t524;
    *(uint8_t*)0x7fff001fecc6 = t525;
    *(uint8_t*)0x7fff001fecc5 = t526;
    *(uint8_t*)0x7fff001fecc4 = t527;
    *(uint8_t*)0x7fff001fecc3 = t528;
    *(uint8_t*)0x7fff001fecc2 = t529;
    *(uint8_t*)0x7fff001fecc1 = t530;
    *(uint64_t*)0x7fff001fecc0 = v5362;

    // 0x141c5f652: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5586;

    // 0x141c5f669: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5f670: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x141c5f681: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5456;

    // 0x141c5f6ac: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x3c;
    *(uint8_t*)0x7fff001fed86 = 0xf1;
    *(uint8_t*)0x7fff001fed85 = 0x37;
    *(uint8_t*)0x7fff001fed84 = 0xed;
    *(uint64_t*)0x7fff001fed80 = v5608;

    // 0x141c5f6c2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5f6cb: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5744;

    // 0x141c5f70d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5f718: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x141c5f723: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5847;

    // 0x141c5f7ad: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x83;
    *(uint8_t*)0x7fff001fecae = 0x6c;
    *(uint8_t*)0x7fff001fecad = 0x45;
    *(uint8_t*)0x7fff001fecac = 0xe1;
    *(uint8_t*)0x7fff001fecab = 0x18;
    *(uint8_t*)0x7fff001fecaa = 0x29;
    *(uint8_t*)0x7fff001feca9 = 0x63;
    *(uint64_t*)0x7fff001feca8 = v6005;

    // 0x141c5f82b: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x8;
    *(uint8_t*)0x7fff001fecb1 = 0xfb;
    *(uint64_t*)0x7fff001fecb0 = v6130;

    // 0x141c5f8eb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x141c5f8f5: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x5a;
    *(uint8_t*)0x7fff001fec9e = 0x61;
    *(uint8_t*)0x7fff001fec9d = 0x35;
    *(uint8_t*)0x7fff001fec9c = 0xe1;
    *(uint8_t*)0x7fff001fec9b = 0x8a;
    *(uint8_t*)0x7fff001fec9a = 0xd3;
    *(uint8_t*)0x7fff001fec99 = 0xcc;
    *(uint64_t*)0x7fff001fec98 = v6372;

    // 0x141c5f94c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x75222b5b3d194b92;

    // 0x141c5f95d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6488;

    // 0x141c5f99e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6574;

    // 0x141c5fa27: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x5e;

    // 0x141c5fa3e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6767;

    // 0x141c5fa53: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6b71c9c96180544e;

    // 0x141c5fa5a: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141c5faad: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb50180c37d5eea7b;

    // 0x141c5fab4: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141c5faf7: mov ecx, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x141c5fb07: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x125ede308d63e1e4;

    // 0x141c5fb23: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7040;

    // 0x141c5fb38: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7068;

    // 0x141c5fbb8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7208;

    // 0x141c5fbc0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7221;

    // 0x141c5fbd1: cmp r12, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x141c5fbd7: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t533;
    *(uint8_t*)0x7fff001fee2c = t533;

    // 0x141c5fc2b: cmp r14, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x141c5fc32: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = t535;
    *(uint8_t*)0x7fff001fee2d = t535;

    // 0x141c5fc62: mov r8d, esi
    *(bytes<0>*)<sym> = t536;

    // 0x141c5fc72: cmp rbx, rcx
    *(bytes<0>*)<sym> = t537;

    // 0x141c5fc79: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t538;
    *(uint8_t*)0x7fff001fee2e = t538;

    // 0x141c5fcb1: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x141c5fcce: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t539;
    *(uint8_t*)0x7fff001fede6 = t540;
    *(uint8_t*)0x7fff001fede5 = t541;
    *(uint8_t*)0x7fff001fede4 = t542;
    *(uint8_t*)0x7fff001fede3 = t543;
    *(uint8_t*)0x7fff001fede2 = t544;
    *(uint8_t*)0x7fff001fede1 = t545;
    *(uint64_t*)0x7fff001fede0 = v7516;

    // 0x141c5fd02: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0x8c;
    *(uint8_t*)0x7fff001fed65 = 0xf1;
    *(uint8_t*)0x7fff001fed64 = 0x5;
    *(uint8_t*)0x7fff001fed63 = 0x36;
    *(uint8_t*)0x7fff001fed62 = 0x1d;
    *(uint8_t*)0x7fff001fed61 = 0x5;
    *(uint64_t*)0x7fff001fed60 = v7578;

    // 0x141c5fd88: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t546;
    *(uint8_t*)0x7fff001feda6 = t547;
    *(uint8_t*)0x7fff001feda5 = t548;
    *(uint8_t*)0x7fff001feda4 = t549;
    *(uint8_t*)0x7fff001feda3 = t550;
    *(uint8_t*)0x7fff001feda2 = t551;
    *(uint8_t*)0x7fff001feda1 = t552;
    *(uint64_t*)0x7fff001feda0 = v7531;

    // 0x141c5fdd1: movzx r8d, r8b
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x141c5fdd5: or r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t555;

    // 0x141c5fddf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7847;

    // 0x141c5fe29: lea r15d, [rdx + r14]
    *(bytes<0>*)<sym> = t556;

    // 0x141c5fe2d: and r15d, 0x3ff
    *(bytes<0>*)<sym> = t557;

    // 0x141c5fe37: cmp r15d, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x141c5fe4f: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7970;

    // 0x141c5fe64: add r14d, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x141c5fe6d: test r14d, 0x3ff
    *(bytes<0>*)<sym> = t560;

    // 0x141c5fe7c: mov r14d, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x141c5fe7f: and r14d, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x141c5fe82: or r14d, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x141c5fe85: add r14d, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x141c5fe8e: test r14d, 0x3ff
    *(bytes<0>*)<sym> = t565;

    // 0x141c5feba: mov r8d, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x141c5fecd: mov ebx, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x141c5ff0d: movzx edx, bl
    *(bytes<0>*)<sym> = t567;

    // 0x141c5ff10: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = t568;
    *(uint8_t*)0x7fff001fed82 = t569;
    *(uint8_t*)0x7fff001fed81 = t570;
    *(uint32_t*)0x7fff001fed80 = v8269;

    // 0x141c5ff18: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8279;

    // 0x141c5ff23: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x17;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x79;
    *(uint8_t*)0x7fff001fed7c = 0x84;
    *(uint8_t*)0x7fff001fed7b = 0xa2;
    *(uint8_t*)0x7fff001fed7a = 0x2c;
    *(uint8_t*)0x7fff001fed79 = 0xb0;
    *(uint64_t*)0x7fff001fed78 = v8301;

    // 0x141c5ff31: mov ecx, edi
    *(bytes<0>*)<sym> = t571;

    // 0x141c5ff33: and ecx, 0xe75fc75a
    *(bytes<0>*)<sym> = t572;

    // 0x141c5ff6d: and edi, 0x32f7f523
    *(bytes<0>*)<sym> = t573;

    // 0x141c5ff73: cmp rsi, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x141c5ff76: adc edx, 0
    *(bytes<0>*)<sym> = t575;

    // 0x141c5ff7c: cmp rsi, rax
    *(bytes<0>*)<sym> = t576;

    // 0x141c5ff7f: sbb edx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x141c5ff8f: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7970;

    // 0x141c5ff93: add edx, 0x197bfa91
    *(bytes<0>*)<sym> = t578;

    // 0x141c5ffe7: lea edx, [rcx + 1]
    *(bytes<0>*)<sym> = t579;

    // 0x141c5ffee: and esi, edx
    *(bytes<0>*)<sym> = t580;

    // 0x141c6000e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t581;
    *(uint8_t*)0x7fff001fee06 = t582;
    *(uint8_t*)0x7fff001fee05 = t583;
    *(uint8_t*)0x7fff001fee04 = t584;
    *(uint8_t*)0x7fff001fee03 = t585;
    *(uint8_t*)0x7fff001fee02 = t586;
    *(uint8_t*)0x7fff001fee01 = t587;
    *(uint64_t*)0x7fff001fee00 = v8574;

    // 0x141c6005b: mov eax, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x141c6005e: or eax, r13d
    *(bytes<0>*)<sym> = t589;

    // 0x141c60063: cmp r12, r14
    *(bytes<0>*)<sym> = t590;

    // 0x141c6006c: cmp rbx, r14
    *(bytes<0>*)<sym> = t591;

    // 0x141c60080: cmp r15, r11
    *(bytes<0>*)<sym> = t592;

    // 0x141c60083: adc r12d, eax
    *(bytes<0>*)<sym> = t593;

    // 0x141c60086: add r10d, r13d
    *(bytes<0>*)<sym> = t594;

    // 0x141c60089: cmp r15, rbx
    *(bytes<0>*)<sym> = t595;

    // 0x141c600a6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8801;

    // 0x141c600ad: adc r10d, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x141c600b0: sub r10d, r12d
    *(bytes<0>*)<sym> = t597;

    // 0x141c600cb: mov ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t598;

    // 0x141c600f2: shr r11d, 2
    *(bytes<0>*)<sym> = t599;

    // 0x141c600f9: cmp rax, rbx
    *(bytes<0>*)<sym> = t600;

    // 0x141c600fc: adc r11d, 0
    *(bytes<0>*)<sym> = t601;

    // 0x141c60133: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t602;
    *(uint8_t*)0x7fff001fee06 = t603;
    *(uint8_t*)0x7fff001fee05 = t604;
    *(uint8_t*)0x7fff001fee04 = t605;
    *(uint8_t*)0x7fff001fee03 = t606;
    *(uint8_t*)0x7fff001fee02 = t607;
    *(uint8_t*)0x7fff001fee01 = t608;
    *(uint64_t*)0x7fff001fee00 = v9051;

    // 0x141c6014e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9076;

    // 0x141c601ab: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9169;

    // 0x141c60216: or ecx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x141c6026c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9302;

    // 0x141c602c9: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v9507;

    // 0x141c602eb: movzx ebx, al
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x141c602ee: or ebx, edx
    *(bytes<0>*)<sym> = t611;

    // 0x141c60301: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9584;

    // 0x141c60315: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9613;

    // 0x141c6036b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9727;

    // 0x141c60379: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9747;

    // 0x141c603ae: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9809;

    // 0x141c603e2: shl eax, 0xf
    *(bytes<0>*)<sym> = t612;

    // 0x141c603fe: cmp r11, r15
    *(bytes<0>*)<sym> = t613;

    // 0x141c60412: cmp rdi, 0x10
    *(bytes<0>*)<sym> = t614;

    // 0x141c60416: adc r12d, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x141c60420: cmp r10, rax
    *(bytes<0>*)<sym> = t616;

    // 0x141c60431: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x17;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0x79;
    *(uint8_t*)0x7fff001fee44 = 0x84;
    *(uint8_t*)0x7fff001fee43 = 0xa2;
    *(uint8_t*)0x7fff001fee42 = 0x2c;
    *(uint8_t*)0x7fff001fee41 = 0xb0;
    *(uint64_t*)0x7fff001fee40 = v9956;

    // 0x141c60438: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v9969;

    // 0x141c6043c: mov qword ptr [r15 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9657;

    // 0x141c60440: mov qword ptr [r15 + 0x10], r9
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9649;

    // 0x141c60444: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t624;
    *(uint8_t*)0x7fff001fee76 = t625;
    *(uint8_t*)0x7fff001fee75 = t626;
    *(uint8_t*)0x7fff001fee74 = t627;
    *(uint8_t*)0x7fff001fee73 = t628;
    *(uint8_t*)0x7fff001fee72 = t629;
    *(uint8_t*)0x7fff001fee71 = t630;
    *(uint64_t*)0x7fff001fee70 = v9769;

    // 0x141c60448: adc r8d, 0
    *(bytes<0>*)<sym> = t631;

    // 0x141c6044c: add r8d, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x141c60476: mov qword ptr [r15 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10092;

    // 0x141c6048a: add eax, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x141c6048c: add eax, 0x72c924bd
    *(bytes<0>*)<sym> = t634;

    // 0x141c604ca: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10175;

    // 0x141c604f2: mov qword ptr [r15 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t635;
    *(uint8_t*)0x7fff001fee96 = t636;
    *(uint8_t*)0x7fff001fee95 = t637;
    *(uint8_t*)0x7fff001fee94 = t638;
    *(uint8_t*)0x7fff001fee93 = t639;
    *(uint8_t*)0x7fff001fee92 = t640;
    *(uint8_t*)0x7fff001fee91 = t641;
    *(uint64_t*)0x7fff001fee90 = v10240;

    // 0x141c60567: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10362;

    // 0x141c605a9: mov qword ptr [r10 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10477;

    // 0x141c605b0: mov qword ptr [r10 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v10469;

    // 0x141c605df: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t642;
    *(uint8_t*)0x7fff001fef2e = t643;
    *(uint8_t*)0x7fff001fef2d = t644;
    *(uint8_t*)0x7fff001fef2c = t645;
    *(uint8_t*)0x7fff001fef2b = t646;
    *(uint8_t*)0x7fff001fef2a = t647;
    *(uint8_t*)0x7fff001fef29 = t648;
    *(uint64_t*)0x7fff001fef28 = v10548;

    // 0x141c6063a: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10649;

    // 0x141c60664: mov qword ptr [r14 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t649;
    *(uint8_t*)0x7fff001fef3e = t650;
    *(uint8_t*)0x7fff001fef3d = t651;
    *(uint8_t*)0x7fff001fef3c = t652;
    *(uint8_t*)0x7fff001fef3b = t653;
    *(uint8_t*)0x7fff001fef3a = t654;
    *(uint8_t*)0x7fff001fef39 = t655;
    *(uint64_t*)0x7fff001fef38 = v10684;

    // 0x141c6068e: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t656;
    *(uint8_t*)0x7fff001fef66 = t657;
    *(uint8_t*)0x7fff001fef65 = t658;
    *(uint8_t*)0x7fff001fef64 = t659;
    *(uint8_t*)0x7fff001fef63 = t660;
    *(uint8_t*)0x7fff001fef62 = t661;
    *(uint8_t*)0x7fff001fef61 = t662;
    *(uint64_t*)0x7fff001fef60 = v10715;

    // 0x141c606a7: mov qword ptr [r14 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10740;

    // 0x141c60749: mov qword ptr [r14 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t663;
    *(uint8_t*)0x7fff001fef96 = t664;
    *(uint8_t*)0x7fff001fef95 = t665;
    *(uint8_t*)0x7fff001fef94 = t666;
    *(uint8_t*)0x7fff001fef93 = t667;
    *(uint8_t*)0x7fff001fef92 = t668;
    *(uint8_t*)0x7fff001fef91 = t669;
    *(uint64_t*)0x7fff001fef90 = v10933;

    // 0x141c60793: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10982;

    // 0x141c608a9: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t670;
    *(uint8_t*)0x7fff001fef9e = t671;
    *(uint8_t*)0x7fff001fef9d = t672;
    *(uint8_t*)0x7fff001fef9c = t673;
    *(uint8_t*)0x7fff001fef9b = t674;
    *(uint8_t*)0x7fff001fef9a = t675;
    *(uint8_t*)0x7fff001fef99 = t676;
    *(uint64_t*)0x7fff001fef98 = v11073;

    // 0x141c608b0: mov qword ptr [rcx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11302;

    // 0x141c608b7: mov qword ptr [rcx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11294;

    // 0x141c60a61: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t681;
    *(uint8_t*)0x7fff001fefb2 = t682;
    *(uint8_t*)0x7fff001fefb1 = t683;
    *(uint64_t*)0x7fff001fefb0 = v11470;

    // 0x141c60a69: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11801;

    // 0x141c60a71: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v11793;

    // 0x141c60b38: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xcd;
    *(uint8_t*)0x7fff001fefde = 0xb6;
    *(uint8_t*)0x7fff001fefdd = 0x80;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0x67;
    *(uint64_t*)0x7fff001fefd8 = v12031;

    // 0x141c60b96: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xe2;
    *(uint8_t*)0x7fff001fefe6 = 0x22;
    *(uint8_t*)0x7fff001fefe5 = 0x4c;
    *(uint8_t*)0x7fff001fefe4 = 0xde;
    *(uint8_t*)0x7fff001fefe3 = 0x5;
    *(uint8_t*)0x7fff001fefe2 = 0x10;
    *(uint8_t*)0x7fff001fefe1 = 0x81;
    *(uint64_t*)0x7fff001fefe0 = v12124;

    // 0x141c60ba8: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12143;

    // 0x141c60bbd: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v12158;

    // 0x1403cd877: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd87c;

    // 0x1403cd884: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403cd888;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v12389;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t684;
    *(uint8_t*)0x7fff001fefee = t685;
    *(uint8_t*)0x7fff001fefed = t686;
    *(uint8_t*)0x7fff001fefec = t687;
    *(uint8_t*)0x7fff001fefeb = t688;
    *(uint8_t*)0x7fff001fefea = t689;
    *(uint8_t*)0x7fff001fefe9 = t690;
    *(uint64_t*)0x7fff001fefe8 = v12419;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0xd9f2506ef4465c1d: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t691;
    *(uint8_t*)0x60d36fe4335381a5 = t691;

    // 0xd9f2506ef4465c1f: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t692;
    *(uint8_t*)0x60d36fe4335381a5 = t692;

    // 0xd9f2506ef4465c21: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t693;
    *(uint8_t*)0x60d36fe4335381a5 = t693;

    // 0xd9f2506ef4465c23: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t694;
    *(uint8_t*)0x60d36fe4335381a5 = t694;

    // 0xd9f2506ef4465c25: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t695;
    *(uint8_t*)0x60d36fe4335381a5 = t695;

    // 0xd9f2506ef4465c27: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t696;
    *(uint8_t*)0x60d36fe4335381a5 = t696;

    // 0xd9f2506ef4465c29: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t697;
    *(uint8_t*)0x60d36fe4335381a5 = t697;

    // 0xd9f2506ef4465c2b: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t698;
    *(uint8_t*)0x60d36fe4335381a5 = t698;

    // 0xd9f2506ef4465c2d: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t699;
    *(uint8_t*)0x60d36fe4335381a5 = t699;

    // 0xd9f2506ef4465c2f: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t700;
    *(uint8_t*)0x60d36fe4335381a5 = t700;

    // 0xd9f2506ef4465c31: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t701;
    *(uint8_t*)0x60d36fe4335381a5 = t701;

    // 0xd9f2506ef4465c33: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t702;
    *(uint8_t*)0x60d36fe4335381a5 = t702;

    // 0xd9f2506ef4465c35: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t703;
    *(uint8_t*)0x60d36fe4335381a5 = t703;

    // 0xd9f2506ef4465c37: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t704;
    *(uint8_t*)0x60d36fe4335381a5 = t704;

    // 0xd9f2506ef4465c39: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t705;
    *(uint8_t*)0x60d36fe4335381a5 = t705;

    // 0xd9f2506ef4465c3b: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t706;
    *(uint8_t*)0x60d36fe4335381a5 = t706;

    // 0xd9f2506ef4465c3d: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t707;
    *(uint8_t*)0x60d36fe4335381a5 = t707;

    // 0xd9f2506ef4465c3f: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t708;
    *(uint8_t*)0x60d36fe4335381a5 = t708;

    // 0xd9f2506ef4465c41: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t709;
    *(uint8_t*)0x60d36fe4335381a5 = t709;

    // 0xd9f2506ef4465c43: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t710;
    *(uint8_t*)0x60d36fe4335381a5 = t710;

    // 0xd9f2506ef4465c45: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t711;
    *(uint8_t*)0x60d36fe4335381a5 = t711;

    // 0xd9f2506ef4465c47: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t712;
    *(uint8_t*)0x60d36fe4335381a5 = t712;

    // 0xd9f2506ef4465c49: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t713;
    *(uint8_t*)0x60d36fe4335381a5 = t713;

    // 0xd9f2506ef4465c4b: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t714;
    *(uint8_t*)0x60d36fe4335381a5 = t714;

    // 0xd9f2506ef4465c4d: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t715;
    *(uint8_t*)0x60d36fe4335381a5 = t715;

    // 0xd9f2506ef4465c4f: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t716;
    *(uint8_t*)0x60d36fe4335381a5 = t716;

    // 0xd9f2506ef4465c51: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t717;
    *(uint8_t*)0x60d36fe4335381a5 = t717;

    // 0xd9f2506ef4465c53: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t718;
    *(uint8_t*)0x60d36fe4335381a5 = t718;

    // 0xd9f2506ef4465c55: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t719;
    *(uint8_t*)0x60d36fe4335381a5 = t719;

    // 0xd9f2506ef4465c57: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t720;
    *(uint8_t*)0x60d36fe4335381a5 = t720;

    // 0xd9f2506ef4465c59: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t721;
    *(uint8_t*)0x60d36fe4335381a5 = t721;

    // 0xd9f2506ef4465c5b: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t722;
    *(uint8_t*)0x60d36fe4335381a5 = t722;

    // 0xd9f2506ef4465c5d: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t723;
    *(uint8_t*)0x60d36fe4335381a5 = t723;

    // 0xd9f2506ef4465c5f: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t724;
    *(uint8_t*)0x60d36fe4335381a5 = t724;

    // 0xd9f2506ef4465c61: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t725;
    *(uint8_t*)0x60d36fe4335381a5 = t725;

    // 0xd9f2506ef4465c63: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t726;
    *(uint8_t*)0x60d36fe4335381a5 = t726;

    // 0xd9f2506ef4465c65: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t727;
    *(uint8_t*)0x60d36fe4335381a5 = t727;

    // 0xd9f2506ef4465c67: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t728;
    *(uint8_t*)0x60d36fe4335381a5 = t728;

    // 0xd9f2506ef4465c69: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t729;
    *(uint8_t*)0x60d36fe4335381a5 = t729;

    // 0xd9f2506ef4465c6b: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t730;
    *(uint8_t*)0x60d36fe4335381a5 = t730;

    // 0xd9f2506ef4465c6d: add byte ptr [rax], al
    *(uint8_t*)0x60d36fe4335381a5 = t731;
    *(uint8_t*)0x60d36fe4335381a5 = t731;
```
