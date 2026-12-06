# Devirtualized pseudocode — chain driver_14043b8fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043b8fe` |
| seed | `0x54018315fa581b5b` |
| insns_emulated | `4000` |
| expected_insns | `1504` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c65628182c1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 6392 |
| stmts after lifting | 2995 |
| constant-only writes before fold | 1353 |
| constant-only writes after fold  | 1353 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 750 |
| CSE duplicate RHS avoided | 114 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x54111c6562816fbd
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c65628182c3
```

## CSE common sub-expressions

```
    t1 = (v3050 + v3469)
    t2 = (v2977 + v3505)
    t3 = (v2977 >> 0x23)
    t4 = (v3507 & v3516)
    t5 = zext<?>(v3533)
    t6 = (v3534 << 0x23)
    t7 = (v3518 - v2850)
    t8 = (v3549 + v3542)
    t9 = (v4379 * v2805)
   t10 = zext<?>(v4400)
   t11 = (v4423 >> 0x1c)
   t12 = zext<?>(v4458)
   t13 = concat(extract<63:8>(v4459), extract<7:0>(v4427))
   t14 = zext<?>(v4486)
   t15 = concat(extract<63:8>(v4487), (extract<7:0>(v4427) & 0x1))
   t16 = concat(extract<63:8>(v4487), (0x2 * (extract<7:0>(v4427) & 0x1)))
   t17 = zext<?>(v4504)
   t18 = concat(extract<63:8>(v4505), (extract<7:0>(v4427) - (0x2 * (extract<7:0>(v4427) & 0x1))))
   t19 = zext<?>(v4530)
   t20 = zext<?>(v4533)
   t21 = zext<?>(v4541)
   t22 = zext<?>(v4551)
   t23 = concat(extract<63:8>(v4476), (extract<7:0>(v4427) & 0x7))
   t24 = zext<?>(v4573)
   t25 = concat(extract<63:8>(v4574), (extract<7:0>(v4427) & 0x7))
   t26 = zext<?>(v4583)
   t27 = concat(extract<63:8>(v4584), (extract<7:0>((0xffffffffffffffff + v4507)) & 0x7))
   t28 = zext<?>(v4593)
   t29 = concat(0x0, (extract<7:0>(v4593) + zext<?>(v4619)))
   t30 = concat(extract<63:8>(v4459), (extract<7:0>(v4427) + 0x1))
   t31 = concat(extract<63:8>(v4459), ((extract<7:0>(v4427) + 0x1) & 0x7))
   t32 = concat(extract<63:8>(v4476), (((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4673)
   t34 = concat(extract<63:8>(v4674), (extract<7:0>((0x6 + v4507)) & 0x7))
   t35 = concat(0x0, ((v4689 == 0) ? 0x1 : 0x0))
   t36 = zext<?>(v4693)
   t37 = concat(extract<63:8>(v4694), (extract<7:0>((v4641 + v4641)) & 0x2))
   t38 = concat(extract<63:8>(v4505), ((extract<7:0>(v4427) - (0x2 * (extract<7:0>(v4427) & 0x1))) + 0x1))
   t39 = concat(extract<63:8>(v4505), (((extract<7:0>(v4427) - (0x2 * (extract<7:0>(v4427) & 0x1))) + 0x1) & 0x7))
   t40 = concat(extract<63:8>(v4476), (((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)))
   t41 = concat(extract<63:8>(v4476), ((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)))
   t42 = concat(extract<63:8>(v4476), (((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)))
   t43 = concat(extract<63:8>(v4505), (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4767)
   t45 = concat(extract<63:8>(v4476), ((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1))
   t46 = concat(extract<63:8>(v4476), (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3))
   t47 = zext<?>(v4784)
   t48 = concat(extract<63:8>(v4785), (extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v4785), ((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)))
   t50 = zext<?>(v4805)
   t51 = concat(extract<63:8>(v4785), (((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) << 0x3))
   t52 = concat(extract<63:8>(v4785), ((((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) << 0x3) | (extract<7:0>((0xffffffffffffffff + v4507)) & 0x7)))
   t53 = concat(extract<63:8>(v4787), (extract<7:0>((0x4 + v4768)) & 0x7))
   t54 = concat(extract<63:8>(v4806), (((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) & 0x7))
   t55 = concat(extract<63:8>(v4768), ~(extract<7:0>((v4749 + v4691))))
   t56 = concat(extract<63:8>(v4584), ((v4843 == 1) ? 0x1 : 0x0))
   t57 = concat(extract<63:8>(v4584), (((v4843 == 1) ? 0x1 : 0x0) & ((v4689 == 0) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((v4856 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, (((v4856 == 1) ? 0x1 : 0x0) | (((v4843 == 1) ? 0x1 : 0x0) & ((v4689 == 0) ? 0x1 : 0x0))))
   t60 = concat(extract<63:8>(v4476), ((((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3) + (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))
   t61 = concat(extract<63:8>(v4476), -(((((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3) + (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0))))
   t62 = concat(extract<63:8>(v4584), ((v4892 == 1) ? 0x1 : 0x0))
   t63 = concat(extract<63:8>(v4584), (((v4892 == 1) ? 0x1 : 0x0) & (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))
   t64 = concat(extract<63:8>(v4505), (((~(v4905) & ~(v4909)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4915)
   t66 = zext<?>(v4918)
   t67 = concat(extract<63:8>(v4505), ((((~(v4905) & ~(v4909)) == 1) ? 0x1 : 0x0) | (((v4892 == 1) ? 0x1 : 0x0) & (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0))))
   t68 = concat(0x0, ((((v4856 == 1) ? 0x1 : 0x0) | (((v4843 == 1) ? 0x1 : 0x0) & ((v4689 == 0) ? 0x1 : 0x0))) - ((((~(v4905) & ~(v4909)) == 1) ? 0x1 : 0x0) | (((v4892 == 1) ? 0x1 : 0x0) & (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))))
   t69 = concat(0x0, (((((v4856 == 1) ? 0x1 : 0x0) | (((v4843 == 1) ? 0x1 : 0x0) & ((v4689 == 0) ? 0x1 : 0x0))) - ((((~(v4905) & ~(v4909)) == 1) ? 0x1 : 0x0) | (((v4892 == 1) ? 0x1 : 0x0) & (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))) << 0x6))
   t70 = concat(extract<63:8>(v4785), (((((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) << 0x3) | (extract<7:0>((0xffffffffffffffff + v4507)) & 0x7)) & 0x3f))
   t71 = concat(extract<63:8>(v4785), ((((((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) << 0x3) | (extract<7:0>((0xffffffffffffffff + v4507)) & 0x7)) & 0x3f) | (((((v4856 == 1) ? 0x1 : 0x0) | (((v4843 == 1) ? 0x1 : 0x0) & ((v4689 == 0) ? 0x1 : 0x0))) - ((((~(v4905) & ~(v4909)) == 1) ? 0x1 : 0x0) | (((v4892 == 1) ? 0x1 : 0x0) & (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))) << 0x6)))
   t72 = zext<?>(v4998)
   t73 = zext<?>(v5006)
   t74 = zext<?>(v5017)
   t75 = zext<?>(v5022)
   t76 = zext<?>(v5030)
   t77 = concat(extract<63:16>(v4950), (extract<15:0>(v4918) + zext<?>(v5041)))
   t78 = zext<?>(v5057)
   t79 = zext<?>(v5073)
   t80 = zext<?>(v5084)
   t81 = zext<?>(v5091)
   t82 = zext<?>(v5099)
   t83 = concat(extract<63:16>(v5092), (extract<15:0>(v5091) + zext<?>(v5109)))
   t84 = zext<?>(v5131)
   t85 = concat(extract<63:16>(v5132), ((extract<15:0>(v4918) + zext<?>(v5041)) + zext<?>(v5125)))
   t86 = zext<?>(v5142)
   t87 = zext<?>(v5151)
   t88 = zext<?>(v5159)
   t89 = zext<?>(v5168)
   t90 = zext<?>(v5177)
   t91 = zext<?>(v5185)
   t92 = zext<?>(v5188)
   t93 = zext<?>(v5196)
   t94 = zext<?>(v5207)
   t95 = zext<?>(v5218)
   t96 = zext<?>(v5226)
   t97 = zext<?>(v5237)
   t98 = zext<?>(v5245)
   t99 = zext<?>(v5253)
  t100 = zext<?>(v5264)
  t101 = zext<?>(v5272)
  t102 = zext<?>(v5280)
  t103 = zext<?>(v5288)
  t104 = zext<?>(v5299)
  t105 = zext<?>(v5307)
  t106 = zext<?>(v5316)
  t107 = zext<?>(v5326)
  t108 = concat(extract<63:16>(v5254), (extract<15:0>(v5253) + zext<?>(v5337)))
  t109 = zext<?>(v5351)
  t110 = zext<?>(v5354)
  t111 = zext<?>(v5365)
  t112 = concat(extract<63:16>(v5254), ((extract<15:0>(v5253) + zext<?>(v5337)) - zext<?>(v5375)))
  t113 = zext<?>(v5389)
  t114 = zext<?>(v5392)
  t115 = zext<?>(v5400)
  t116 = concat(extract<63:16>(v5393), (extract<15:0>(v5392) + zext<?>(v5410)))
  t117 = concat(extract<63:16>(v5254), (((extract<15:0>(v5253) + zext<?>(v5337)) - zext<?>(v5375)) + zext<?>(v5426)))
  t118 = zext<?>(v5440)
  t119 = zext<?>(v5449)
  t120 = zext<?>(v5460)
  t121 = zext<?>(v5468)
  t122 = zext<?>(v5478)
  t123 = zext<?>(v5497)
  t124 = zext<?>(v5505)
  t125 = zext<?>(v5513)
  t126 = zext<?>(v5521)
  t127 = zext<?>(v5528)
  t128 = zext<?>(v5536)
  t129 = zext<?>(v5539)
  t130 = zext<?>(v5550)
  t131 = zext<?>(v5560)
  t132 = zext<?>(v5568)
  t133 = zext<?>(v5573)
  t134 = zext<?>(v5581)
  t135 = zext<?>(v5586)
  t136 = zext<?>(v5595)
  t137 = zext<?>(v5604)
  t138 = zext<?>(v5611)
  t139 = zext<?>(v5619)
  t140 = zext<?>(v5628)
  t141 = zext<?>(v5633)
  t142 = zext<?>(v5641)
  t143 = zext<?>(v5650)
  t144 = zext<?>(v5658)
  t145 = zext<?>(v5671)
  t146 = zext<?>(v5681)
  t147 = zext<?>(v5691)
  t148 = zext<?>(v5701)
  t149 = zext<?>(v5706)
  t150 = zext<?>(v5716)
  t151 = zext<?>(v5726)
  t152 = concat(0x0, (((~(v5743) & ~(v5747)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v5759)
  t154 = concat(extract<63:16>(v5727), (extract<15:0>(v5726) + zext<?>(v5770)))
  t155 = zext<?>(v5784)
  t156 = zext<?>(v5789)
  t157 = zext<?>(v5794)
  t158 = zext<?>(v5802)
  t159 = zext<?>(v5811)
  t160 = zext<?>(v5819)
  t161 = zext<?>(v5827)
  t162 = zext<?>(v5836)
  t163 = zext<?>(v5845)
  t164 = zext<?>(v5856)
  t165 = zext<?>(v5867)
  t166 = zext<?>(v5875)
  t167 = zext<?>(v5885)
  t168 = zext<?>(v5893)
  t169 = zext<?>(v5903)
  t170 = zext<?>(v5911)
  t171 = zext<?>(v5922)
  t172 = zext<?>(v5932)
  t173 = zext<?>(v5943)
  t174 = zext<?>(v5952)
  t175 = zext<?>(v5962)
  t176 = zext<?>(v5972)
  t177 = zext<?>(v5980)
  t178 = zext<?>(v5983)
  t179 = zext<?>(v5992)
  t180 = zext<?>(v6002)
  t181 = zext<?>(v6012)
  t182 = zext<?>(v6022)
  t183 = zext<?>(v6030)
  t184 = zext<?>(v6040)
  t185 = concat(extract<63:16>(v5993), (extract<15:0>(v5992) + zext<?>(v6052)))
  t186 = concat(extract<63:16>(v6031), ((extract<15:0>(v6030) + extract<15:0>((v5776 + (v5760 * 0x4)))) + zext<?>(v6068)))
  t187 = zext<?>(v6082)
  t188 = zext<?>(v6091)
  t189 = zext<?>(v6101)
  t190 = zext<?>(v6109)
  t191 = zext<?>(v6118)
  t192 = zext<?>(v6136)
  t193 = zext<?>(v6145)
  t194 = zext<?>(v6153)
  t195 = zext<?>(v6156)
  t196 = zext<?>(v6165)
  t197 = zext<?>(v6173)
  t198 = zext<?>(v6176)
  t199 = concat(extract<63:16>(v6177), (extract<15:0>(v6176) + zext<?>(v6186)))
  t200 = concat(extract<63:16>(v6083), (extract<15:0>(v6082) + zext<?>(v6202)))
  t201 = zext<?>(v6216)
  t202 = zext<?>(v6225)
  t203 = zext<?>(v6238)
  t204 = zext<?>(v6246)
  t205 = zext<?>(v6255)
  t206 = zext<?>(v6266)
  t207 = zext<?>(v6274)
  t208 = zext<?>(v6282)
  t209 = zext<?>(v6291)
  t210 = zext<?>(v6302)
  t211 = zext<?>(v6313)
  t212 = concat(extract<63:16>(v6236), ((extract<15:0>(v6225) + 0x2a7) + zext<?>(v6323)))
  t213 = zext<?>(v6337)
  t214 = concat(extract<63:16>(v6236), (((extract<15:0>(v6225) + 0x2a7) + zext<?>(v6323)) - zext<?>(v6347)))
  t215 = zext<?>(v6373)
  t216 = zext<?>(v6381)
  t217 = (v6393 ^ v6389)
  t218 = (v6395 * v6389)
  t219 = (v6406 >> 0x3c)
  t220 = (v6415 >> 0x20)
  t221 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t222 = zext<?>(v6433)
  t223 = zext<?>(v6443)
  t224 = (v6424 ^ v6402)
  t225 = (v6451 * v6389)
  t226 = (v6464 ^ v6462)
  t227 = (v6466 * v6462)
  t228 = (v6477 >> 0x3c)
  t229 = (v6486 >> 0x20)
  t230 = (v6488 >> (zext<64>(extract<7:0>(v6479)) & 0x3f))
  t231 = (v6504 ^ v6502)
  t232 = (v6506 * v6502)
  t233 = (v6517 >> 0x3c)
  t234 = (v6526 >> 0x20)
  t235 = (v6528 >> (zext<64>(extract<7:0>(v6519)) & 0x3f))
  t236 = (v6495 ^ v6473)
  t237 = (v6542 * v6462)
  t238 = (v6535 ^ v6513)
  t239 = (v6553 * v6502)
  t240 = zext<?>(v6564)
  t241 = zext<?>(v6576)
  t242 = zext<?>(v6586)
  t243 = zext<?>(v6601)
  t244 = zext<?>(v6615)
  t245 = zext<?>(v6623)
  t246 = zext<?>(v6635)
  t247 = zext<?>(v6644)
  t248 = zext<?>(v6647)
  t249 = zext<?>(v6650)
  t250 = zext<?>(v6668)
  t251 = zext<?>(v6683)
  t252 = zext<?>(v6700)
  t253 = zext<?>(v6715)
  t254 = (v6549 ^ v6458)
  t255 = (v6752 + v6734)
  t256 = (v6560 ^ v6458)
  t257 = concat(0x0, ((v6784 == 1) ? 0x1 : 0x0))
  t258 = (v6790 ^ v6788)
  t259 = (v6792 * v6788)
  t260 = (v6803 >> 0x3c)
  t261 = (v6812 >> 0x20)
  t262 = (v6814 >> (zext<64>(extract<7:0>(v6805)) & 0x3f))
  t263 = (v6821 ^ v6799)
  t264 = (v6828 * v6788)
  t265 = (v6835 ^ v6458)
  t266 = concat(0x0, ((v6854 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6860)
  t268 = (v6879 ^ v6877)
  t269 = (v6881 * v6877)
  t270 = (v6892 >> 0x3c)
  t271 = (v6901 >> 0x20)
  t272 = (v6903 >> (zext<64>(extract<7:0>(v6894)) & 0x3f))
  t273 = (v6910 ^ v6888)
  t274 = (v6917 * v6877)
  t275 = (v6924 ^ v6458)
  t276 = concat(0x0, ((v6950 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v6954)
  t278 = (v6968 ^ v6964)
  t279 = (v6970 * v6964)
  t280 = (v6981 >> 0x3c)
  t281 = (v6990 >> 0x20)
  t282 = (v6992 >> (zext<64>(extract<7:0>(v6983)) & 0x3f))
  t283 = (v6999 ^ v6977)
  t284 = (v7015 ^ v7013)
  t285 = (v7017 * v7013)
  t286 = (v7028 >> 0x3c)
  t287 = (v7037 >> 0x20)
  t288 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
  t289 = (v7006 * v6964)
  t290 = (v7046 ^ v7024)
  t291 = (v7057 * v7013)
  t292 = (v7064 ^ v7053)
  t293 = (v7077 ^ v7075)
  t294 = (v7081 * v7075)
  t295 = (v7092 >> 0x3c)
  t296 = (v7101 >> 0x20)
  t297 = (v7103 >> (zext<64>(extract<7:0>(v7094)) & 0x3f))
  t298 = (v7117 ^ v7068)
  t299 = (v7110 ^ v7088)
  t300 = (v7139 * v7075)
  t301 = (v7146 ^ v7053)
  t302 = (v7157 ^ v7150)
  t303 = zext<?>(v7181)
  t304 = (v6754 * v7182)
  t305 = (v7241 - v7200)
  t306 = (v7255 | v7166)
  t307 = concat(0xf42948, ((v7262 == 1) ? 0x1 : 0x0))
  t308 = (v7268 ^ v7266)
  t309 = (v7270 * v7266)
  t310 = (v7281 >> 0x3c)
  t311 = (v7290 >> 0x20)
  t312 = (v7292 >> (zext<64>(extract<7:0>(v7283)) & 0x3f))
  t313 = (v7299 ^ v7277)
  t314 = (v7306 * v7266)
  t315 = concat(0x0, (0x1 & ((v7262 == 1) ? 0x1 : 0x0)))
  t316 = (v7313 ^ v7053)
  t317 = (v7331 ^ v7324)
  t318 = concat(0x0, ((v7345 == 1) ? 0x1 : 0x0))
  t319 = (v7364 ^ v7362)
  t320 = (v7366 * v7362)
  t321 = (v7377 >> 0x3c)
  t322 = (v7386 >> 0x20)
  t323 = (v7388 >> (zext<64>(extract<7:0>(v7379)) & 0x3f))
  t324 = zext<?>(v7403)
  t325 = zext<?>(v7406)
  t326 = (v7395 ^ v7373)
  t327 = (v7425 * v7362)
  t328 = (v7432 ^ v7053)
  t329 = (v7251 + v7200)
  t330 = (v7462 - v7454)
  t331 = (v7472 + v7464)
  t332 = (v7474 * v7407)
  t333 = (v7482 + v7454)
  t334 = (v7498 ^ v7494)
  t335 = (v7500 * v7494)
  t336 = (v7511 >> 0x3c)
  t337 = (v7520 >> 0x20)
  t338 = (v7522 >> (zext<64>(extract<7:0>(v7513)) & 0x3f))
  t339 = (v7538 ^ v7536)
  t340 = (v7542 * v7536)
  t341 = (v7553 >> 0x3c)
  t342 = (v7562 >> 0x20)
  t343 = (v7564 >> (zext<64>(extract<7:0>(v7555)) & 0x3f))
  t344 = (v7529 ^ v7507)
  t345 = (v7578 * v7494)
  t346 = (v7571 ^ v7549)
  t347 = (v7589 * v7536)
  t348 = (v7585 ^ v7596)
  t349 = (v7607 ^ v7600)
  t350 = (v7618 ^ v7616)
  t351 = (v7620 * v7616)
  t352 = (v7631 >> 0x3c)
  t353 = (v7640 >> 0x20)
  t354 = (v7642 >> (zext<64>(extract<7:0>(v7633)) & 0x3f))
  t355 = (v7649 ^ v7627)
  t356 = (v7656 * v7616)
  t357 = (v7663 ^ v7596)
  t358 = (v7674 ^ v7667)
  t359 = (v7685 ^ v7683)
  t360 = (v7689 * v7683)
  t361 = (v7700 >> 0x3c)
  t362 = (v7709 >> 0x20)
  t363 = (v7711 >> (zext<64>(extract<7:0>(v7702)) & 0x3f))
  t364 = (v7676 | v7609)
  t365 = (v7718 ^ v7696)
  t366 = (v7732 * v7683)
  t367 = (v7739 ^ v7596)
  t368 = (v7750 ^ v7743)
  t369 = (v7772 - v7486)
  t370 = (v7752 | v7725)
  t371 = concat(0x0, ((v7813 == 1) ? 0x1 : 0x0))
  t372 = (v7825 ^ v7823)
  t373 = (v7827 * v7823)
  t374 = (v7838 >> 0x3c)
  t375 = (v7847 >> 0x20)
  t376 = (v7849 >> (zext<64>(extract<7:0>(v7840)) & 0x3f))
  t377 = (v7856 ^ v7834)
  t378 = (v7881 * v7823)
  t379 = (v7888 ^ v7596)
  t380 = (v7910 - v7486)
  t381 = (v7981 + v7920)
  t382 = (v8078 - v8070)
  t383 = (v8080 + 0x56553)
  t384 = (v8661 - v7486)
  t385 = (v8695 + v8687)
  t386 = (v8070 + v2792)
  t387 = (v8721 + v8713)
  t388 = (v8781 * v8777)
  t389 = (v8787 * v8779)
  t390 = (v8769 + v8783)
  t391 = (v8848 + v8844)
  t392 = (v8794 - v8844)
  t393 = (v8834 - v8844)
  t394 = (v8874 * v8858)
  t395 = (v8850 + v8876)
  t396 = (v8866 - v8876)
  t397 = (v8858 - v8876)
  t398 = (v9016 - v9018)
  t399 = (v9073 + v9018)
  t400 = zext<?>(v9225)
  t401 = zext<?>(v9228)
  t402 = zext<?>(v9236)
  t403 = zext<?>(v9241)
  t404 = zext<?>(v9246)
  t405 = zext<?>(v9255)
  t406 = zext<?>(v9260)
  t407 = zext<?>(v9271)
  t408 = zext<?>(v9279)
  t409 = zext<?>(v9292)
  t410 = zext<?>(v9300)
  t411 = zext<?>(v9315)
  t412 = concat(0x0, (((~(v9334) & ~(v9338)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v9367)
  t414 = concat(extract<63:16>(v9316), (extract<15:0>(v9315) + zext<?>(v9380)))
  t415 = zext<?>(v9404)
  t416 = zext<?>(v9407)
  t417 = zext<?>(v9415)
  t418 = zext<?>(v9424)
  t419 = (v9433 * v9425)
  t420 = (v9439 * v9425)
  t421 = (v9447 * v7182)
  t422 = (v9435 + v9455)
  t423 = (v9441 - v9455)
  t424 = (v9475 + v9467)
  t425 = (v9497 - v9485)
  t426 = (v9499 * v7407)
  t427 = (v9520 - v9485)
  t428 = (v9528 - v9507)
  t429 = (v9550 + v9467)
  t430 = (v9557 - v9485)
  t431 = (v9565 - v9507)
  t432 = (v9631 + v9581)
  t433 = (v9721 + v9467)
  t434 = (v9459 + v9485)
  t435 = (v9725 - v9485)
  t436 = (v9733 + v9507)
  t437 = (v9741 - v9507)
  t438 = (v9803 + v9795)
  t439 = (v9829 - v9836)
  t440 = (v9846 + v9838)
  t441 = (v9879 - v9860)
  t442 = (v9891 + v9883)
  t443 = (v9913 | v7159)
  t444 = concat(extract<63:8>(v9860), 0x0)
  t445 = concat(extract<63:8>(v9883), 0x70)
  t446 = (v9915 | v7119)
  t447 = concat(extract<63:8>(v9979), ((v9938 == 0) ? 0x1 : 0x0))
  t448 = zext<?>(v10027)
  t449 = zext<?>(v10035)
  t450 = zext<?>(v10051)
  t451 = zext<?>(v10054)
  t452 = (v10064 * v10071)
  t453 = (v10079 * v10077)
  t454 = (v10081 + v10071)
  t455 = (v10175 * v10073)
  t456 = (v10177 - v10071)
  t457 = (v10171 + v10181)
  t458 = (v10280 + v10276)
  t459 = (v10321 | v10323)
  t460 = (v10325 | v10332)
  t461 = (v10334 * v10341)
  t462 = -(v10343)
  t463 = (v10349 + v10357)
  t464 = (v10341 - v10343)
  t465 = (v10401 + v10393)
  t466 = (v10430 + v6734)
  t467 = (v10432 * v10319)
  t468 = (v10444 - v10440)
  t469 = (v10454 + v10446)
  t470 = (v10456 * v10332)
  t471 = (v10464 + v10440)
  t472 = (v10476 - v10468)
  t473 = (v10486 + v10478)
  t474 = (v10508 - v10500)
  t475 = (v10524 + v10500)
  t476 = (v10534 - v10526)
  t477 = (v10500 + v10522)
  t478 = (v10560 + v10552)
  t479 = (v10635 * v10639)
  t480 = (v10645 + v10641)
  t481 = (v10641 - v10655)
  t482 = (v10667 + v10659)
  t483 = (v10669 * v10332)
  t484 = (v10659 - v10677)
  t485 = (v10689 + v10681)
  t486 = (v10637 * v10705)
  t487 = (v10705 + v10711)
  t488 = (v10739 + v10731)
  t489 = (v10707 + v2818)
  t490 = (v10753 + v10655)
  t491 = (v10761 + v10677)
  t492 = (v10801 + v10793)
  t493 = (v10803 + v8737)
  t494 = extract<63:56>(v2048)
  t495 = extract<55:48>(v2048)
  t496 = extract<47:40>(v2048)
  t497 = extract<39:32>(v2048)
  t498 = extract<31:24>(v2048)
  t499 = extract<23:16>(v2048)
  t500 = extract<15:8>(v2048)
  t501 = extract<63:56>(v2050)
  t502 = extract<55:48>(v2050)
  t503 = extract<47:40>(v2050)
  t504 = extract<39:32>(v2050)
  t505 = extract<31:24>(v2050)
  t506 = extract<23:16>(v2050)
  t507 = extract<15:8>(v2050)
  t508 = extract<63:56>(v2054)
  t509 = extract<55:48>(v2054)
  t510 = extract<47:40>(v2054)
  t511 = extract<39:32>(v2054)
  t512 = extract<31:24>(v2054)
  t513 = extract<23:16>(v2054)
  t514 = extract<15:8>(v2054)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2056)
  t523 = extract<55:48>(v2056)
  t524 = extract<47:40>(v2056)
  t525 = extract<39:32>(v2056)
  t526 = extract<31:24>(v2056)
  t527 = extract<23:16>(v2056)
  t528 = extract<15:8>(v2056)
  t529 = extract<63:56>(v2051)
  t530 = extract<55:48>(v2051)
  t531 = extract<47:40>(v2051)
  t532 = extract<39:32>(v2051)
  t533 = extract<31:24>(v2051)
  t534 = extract<23:16>(v2051)
  t535 = extract<15:8>(v2051)
  t536 = extract<63:56>(v2053)
  t537 = extract<55:48>(v2053)
  t538 = extract<47:40>(v2053)
  t539 = extract<39:32>(v2053)
  t540 = extract<31:24>(v2053)
  t541 = extract<23:16>(v2053)
  t542 = extract<15:8>(v2053)
  t543 = extract<63:56>(v2055)
  t544 = extract<55:48>(v2055)
  t545 = extract<47:40>(v2055)
  t546 = extract<39:32>(v2055)
  t547 = extract<31:24>(v2055)
  t548 = extract<23:16>(v2055)
  t549 = extract<15:8>(v2055)
  t550 = extract<63:56>(v2057)
  t551 = extract<55:48>(v2057)
  t552 = extract<47:40>(v2057)
  t553 = extract<39:32>(v2057)
  t554 = extract<31:24>(v2057)
  t555 = extract<23:16>(v2057)
  t556 = extract<15:8>(v2057)
  t557 = extract<63:56>(v2403)
  t558 = extract<55:48>(v2403)
  t559 = extract<47:40>(v2403)
  t560 = extract<39:32>(v2403)
  t561 = extract<31:24>(v2403)
  t562 = extract<23:16>(v2403)
  t563 = extract<15:8>(v2403)
  t564 = extract<63:56>(v2059)
  t565 = extract<55:48>(v2059)
  t566 = extract<47:40>(v2059)
  t567 = extract<39:32>(v2059)
  t568 = extract<31:24>(v2059)
  t569 = extract<23:16>(v2059)
  t570 = extract<15:8>(v2059)
  t571 = extract<63:56>(v2049)
  t572 = extract<55:48>(v2049)
  t573 = extract<47:40>(v2049)
  t574 = extract<39:32>(v2049)
  t575 = extract<31:24>(v2049)
  t576 = extract<23:16>(v2049)
  t577 = extract<15:8>(v2049)
  t578 = extract<63:56>(v2805)
  t579 = extract<55:48>(v2805)
  t580 = extract<47:40>(v2805)
  t581 = extract<39:32>(v2805)
  t582 = extract<31:24>(v2805)
  t583 = extract<23:16>(v2805)
  t584 = extract<15:8>(v2805)
  t585 = extract<63:56>(v2893)
  t586 = extract<55:48>(v2893)
  t587 = extract<47:40>(v2893)
  t588 = extract<39:32>(v2893)
  t589 = extract<31:24>(v2893)
  t590 = extract<23:16>(v2893)
  t591 = extract<15:8>(v2893)
  t592 = extract<63:56>(v2985)
  t593 = extract<55:48>(v2985)
  t594 = extract<47:40>(v2985)
  t595 = extract<39:32>(v2985)
  t596 = extract<31:24>(v2985)
  t597 = extract<23:16>(v2985)
  t598 = extract<15:8>(v2985)
  t599 = extract<63:56>(v3011)
  t600 = extract<55:48>(v3011)
  t601 = extract<47:40>(v3011)
  t602 = extract<39:32>(v3011)
  t603 = extract<31:24>(v3011)
  t604 = extract<23:16>(v3011)
  t605 = extract<15:8>(v3011)
  t606 = extract<63:56>(v3024)
  t607 = extract<55:48>(v3024)
  t608 = extract<47:40>(v3024)
  t609 = extract<39:32>(v3024)
  t610 = extract<31:24>(v3024)
  t611 = extract<23:16>(v3024)
  t612 = extract<15:8>(v3024)
  t613 = extract<63:56>(v3037)
  t614 = extract<55:48>(v3037)
  t615 = extract<47:40>(v3037)
  t616 = extract<39:32>(v3037)
  t617 = extract<31:24>(v3037)
  t618 = extract<23:16>(v3037)
  t619 = extract<15:8>(v3037)
  t620 = extract<63:56>(v3471)
  t621 = extract<55:48>(v3471)
  t622 = extract<47:40>(v3471)
  t623 = extract<39:32>(v3471)
  t624 = extract<31:24>(v3471)
  t625 = extract<23:16>(v3471)
  t626 = extract<15:8>(v3471)
  t627 = (v3518 - v3505)
  t628 = (extract<31:0>(v3509) + zext<?>(v3527))
  t629 = extract<31:0>(v4381)
  t630 = extract<31:0>(v4427)
  t631 = extract<31:0>(v4478)
  t632 = extract<63:56>(v4425)
  t633 = extract<55:48>(v4425)
  t634 = extract<47:40>(v4425)
  t635 = extract<39:32>(v4425)
  t636 = extract<31:24>(v4425)
  t637 = extract<23:16>(v4425)
  t638 = extract<15:8>(v4425)
  t639 = extract<31:0>(v4517)
  t640 = (v4530 & 0xfffff)
  t641 = (v4400 & 0xfffff)
  t642 = extract<31:0>((0xffffffffffffffff + v4507))
  t643 = (extract<31:0>(v4517) >> 0x1f)
  t644 = (extract<7:0>(v4427) & 0x7)
  t645 = ((extract<7:0>(v4427) & 0x7) - ((extract<7:0>(v4427) + 0x1) & 0x7))
  t646 = extract<31:0>((0x6 + v4507))
  t647 = ((extract<7:0>((0x6 + v4507)) & 0x7) - 0x7)
  t648 = extract<31:0>((v4641 + v4641))
  t649 = ((extract<7:0>((0xffffffffffffffff + v4507)) & 0x7) - 0x6)
  t650 = (((extract<7:0>(v4427) + 0x1) & 0x7) - (((extract<7:0>(v4427) - (0x2 * (extract<7:0>(v4427) & 0x1))) + 0x1) & 0x7))
  t651 = ((extract<7:0>((0xffffffffffffffff + v4507)) & 0x7) - (extract<7:0>((0x6 + v4507)) & 0x7))
  t652 = extract<31:0>((v4749 + v4691))
  t653 = extract<31:0>((0x4 + v4768))
  t654 = extract<31:0>(v4797)
  t655 = (~(extract<7:0>((v4749 + v4691))) & 0x7)
  t656 = ((extract<7:0>((0x4 + v4768)) & 0x7) - 0x3)
  t657 = (-(((((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3) + (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0))) & 0x7)
  t658 = ((((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) & 0x7) - (extract<7:0>((0x4 + v4768)) & 0x7))
  t659 = extract<31:0>(v4913)
  t660 = (v4915 >> 0x14)
  t661 = (v4400 & 0x44f8b)
  t662 = (v4998 + v4998)
  t663 = extract<31:0>((v4415 + v5015))
  t664 = (v5017 & 0xfffff)
  t665 = -(v5006)
  t666 = (v4541 - v4533)
  t667 = (v4551 >> 0x13)
  t668 = extract<31:0>((0xc4f8b + (v4415 + v5031)))
  t669 = extract<31:0>((v5058 + (v5076 * 0x2)))
  t670 = (v5084 & 0x2fd)
  t671 = (v5073 & 0xfffff)
  t672 = (v5022 - v5099)
  t673 = (v5022 - 0xc4f8b)
  t674 = extract<31:0>(v5076)
  t675 = (extract<31:0>(v5134) - extract<31:0>(v5115))
  t676 = (v5142 << 0x14)
  t677 = (v5151 + v5099)
  t678 = (v5159 + 0x97e00000)
  t679 = (v5168 >> (zext<32>(((((((extract<7:0>((0x4 + v4768)) - (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)) - (((((((((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0) + (extract<7:0>(v4593) + zext<?>(v4619))) + zext<?>(v4719)) - zext<?>(v4735)) - (extract<7:0>((v4641 + v4641)) & 0x2)) + 0x1) | 0x3)) << 0x3) | (extract<7:0>((0xffffffffffffffff + v4507)) & 0x7)) & 0x3f) | (((((v4856 == 1) ? 0x1 : 0x0) | (((v4843 == 1) ? 0x1 : 0x0) & ((v4689 == 0) ? 0x1 : 0x0))) - ((((~(v4905) & ~(v4909)) == 1) ? 0x1 : 0x0) | (((v4892 == 1) ? 0x1 : 0x0) & (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0)))) << 0x6))) & 0x1f))
  t680 = extract<31:0>((v5178 + v4415))
  t681 = (v4400 & v5177)
  t682 = (v5188 + v5188)
  t683 = (v5185 - v5196)
  t684 = (v5177 >> 0x14)
  t685 = (v5218 + extract<31:0>(v5076))
  t686 = (v5177 >> 0x13)
  t687 = (v5237 & v5084)
  t688 = (v5226 - v5245)
  t689 = (v5177 & 0xfffff)
  t690 = (v5185 & 0xfffff)
  t691 = (0x44f8b & v5207)
  t692 = (0xc4f8b + v5207)
  t693 = (v5207 & 0xfffff)
  t694 = (v5280 + v5280)
  t695 = (v5288 & 0xfffff)
  t696 = -(v5307)
  t697 = (v5272 - v5264)
  t698 = extract<31:0>((v5208 + v5327))
  t699 = (v5351 + 0xc4f8b)
  t700 = (v5299 >> 0x13)
  t701 = (v5272 - v5299)
  t702 = extract<31:0>((v5366 + (v5381 * 0x2)))
  t703 = (v5389 & 0x2fd)
  t704 = (v5354 & 0xfffff)
  t705 = (v5316 - v5400)
  t706 = (v5316 - v5299)
  t707 = (extract<31:0>(v5432) - extract<31:0>(v5416))
  t708 = (v5440 + 0x97e)
  t709 = (v5449 << 0x14)
  t710 = (v5460 | v5400)
  t711 = (v5449 & 0xffc)
  t712 = (v5468 & 0x3ff800)
  t713 = (v5497 >> 0xb)
  t714 = (v5478 >> 0x2)
  t715 = (v5513 * 0x597)
  t716 = (v5505 << 0xa)
  t717 = extract<31:0>((v5529 + (v5506 * 0x4)))
  t718 = (v5536 + v5521)
  t719 = (v5468 & 0x7ff)
  t720 = (v5550 << 0xa)
  t721 = extract<31:0>((v5561 + (v5551 * 0x4)))
  t722 = (v5568 >> 0xb)
  t723 = (v5550 * 0x4b)
  t724 = (v5573 + v5581)
  t725 = (v5586 + v5539)
  t726 = (v5505 * 0x597)
  t727 = (v5604 >> 0xb)
  t728 = (v5611 + v5595)
  t729 = (v5550 * 0x597)
  t730 = (v5568 << 0xb)
  t731 = (v5633 + v5628)
  t732 = (v5604 << 0xb)
  t733 = (v5650 + v5641)
  t734 = (v5641 & 0x3fffff)
  t735 = (v5658 & 0x3fffff)
  t736 = (v5658 & 0xfffff)
  t737 = extract<31:0>((v5659 + v5699))
  t738 = (v5701 & 0xfffff)
  t739 = (v5706 >> 0x7)
  t740 = (v5681 >> 0x14)
  t741 = (v5628 - v5671)
  t742 = (v5681 - v5671)
  t743 = ((extract<31:0>(v5749) + v5619) + zext<?>(v5753))
  t744 = (v5706 - v5691)
  t745 = extract<31:0>((v5776 + (v5760 * 0x4)))
  t746 = extract<31:0>((v5785 + v5787))
  t747 = (v5789 << 0xd)
  t748 = (v5658 + v5716)
  t749 = (v5716 | v5794)
  t750 = (v5811 & v5701)
  t751 = (v5802 + 0x8e73b)
  t752 = (v5827 + v5794)
  t753 = (v5819 + v5819)
  t754 = (v5836 - v5845)
  t755 = (v5856 & 0x3ff)
  t756 = (v5867 << 0x9)
  t757 = (v5856 << 0x9)
  t758 = (v5885 & 0x80000)
  t759 = (v5875 & v5856)
  t760 = (v5903 + v5903)
  t761 = extract<31:0>((v5894 + v5876))
  t762 = extract<31:24>((v5894 + v5876))
  t763 = extract<23:16>((v5894 + v5876))
  t764 = extract<15:8>((v5894 + v5876))
  t765 = (v5856 + v5922)
  t766 = (v5932 - v5911)
  t767 = (v5789 & 0xfff)
  t768 = (v5952 >> 0x6)
  t769 = (v5706 >> 0x13)
  t770 = extract<31:0>((v5973 + (v5785 * 0x2)))
  t771 = (v5980 + 0x54e)
  t772 = (v5983 & v5962)
  t773 = (v5856 & 0xfffff)
  t774 = (v5943 & 0xfffff)
  t775 = (v6012 >> 0xd)
  t776 = (v5952 >> 0x7)
  t777 = (v5836 & 0xfffff)
  t778 = (v6040 - v6002)
  t779 = (v6040 - v5706)
  t780 = (extract<31:0>(v6074) - extract<31:0>(v6058))
  t781 = (v5932 & 0xfffff)
  t782 = (v6002 >> 0xb)
  t783 = (0x2a7 + v6082)
  t784 = (v6109 << 0x9)
  t785 = (v5922 - v5875)
  t786 = ((v6118 + v6101) + zext<?>(v6130))
  t787 = (v6002 >> 0x13)
  t788 = extract<31:0>((v6146 + (v6083 * 0x2)))
  t789 = (v6153 + 0x54e)
  t790 = (v5893 >> 0x13)
  t791 = extract<31:0>((v6166 + (v6137 * 0x2)))
  t792 = (v6173 & v6156)
  t793 = (v6091 - v6012)
  t794 = (v6091 - v5922)
  t795 = (extract<31:0>(v6208) + v6136)
  t796 = (v6216 - extract<31:0>(v6192))
  t797 = (v6225 << 0x7)
  t798 = (v6238 + v6022)
  t799 = (v6246 + 0x15380)
  t800 = (v6255 & 0x7ffff)
  t801 = (v6255 & v5943)
  t802 = (v6266 + v5943)
  t803 = (v6274 + v6274)
  t804 = (v6282 - v6291)
  t805 = (v6282 & 0xfffff)
  t806 = (v6313 - v6012)
  t807 = (v6302 & 0xfffff)
  t808 = (v6313 - v6337)
  t809 = extract<31:24>((0xffc & extract<31:0>(v6353)))
  t810 = extract<23:16>((0xffc & extract<31:0>(v6353)))
  t811 = extract<15:8>((0xffc & extract<31:0>(v6353)))
  t812 = extract<7:0>((0xffc & extract<31:0>(v6353)))
  t813 = (0xffc & extract<31:0>(v6353))
  t814 = (extract<31:0>(v6353) << 0x14)
  t815 = (v6373 | v6337)
  t816 = (0x3ff800 & v6381)
  t817 = (v6381 & 0x7ff)
  t818 = (v6443 * 0x2ce)
  t819 = extract<31:24>(v6564)
  t820 = extract<23:16>(v6564)
  t821 = extract<15:8>(v6564)
  t822 = extract<7:0>(v6564)
  t823 = (v6564 << 0xb)
  t824 = (v6433 >> 0xb)
  t825 = extract<31:24>(v6586)
  t826 = extract<23:16>(v6586)
  t827 = extract<15:8>(v6586)
  t828 = extract<7:0>(v6586)
  t829 = (v6586 * 0x4b9)
  t830 = extract<31:24>(v6601)
  t831 = extract<23:16>(v6601)
  t832 = extract<15:8>(v6601)
  t833 = extract<7:0>(v6601)
  t834 = (v6601 << 0xb)
  t835 = (v6443 * 0x4b9)
  t836 = extract<31:24>(v6623)
  t837 = extract<23:16>(v6623)
  t838 = extract<15:8>(v6623)
  t839 = extract<7:0>(v6623)
  t840 = (v6615 + v6623)
  t841 = extract<31:0>((v6636 + v6577))
  t842 = extract<31:0>((v6577 + v6636))
  t843 = (v6647 + 0xbb77f)
  t844 = extract<31:24>(v6650)
  t845 = extract<23:16>(v6650)
  t846 = extract<15:8>(v6650)
  t847 = extract<7:0>(v6650)
  t848 = (v6635 & 0x3fffff)
  t849 = extract<31:24>(v6668)
  t850 = extract<23:16>(v6668)
  t851 = extract<15:8>(v6668)
  t852 = extract<7:0>(v6668)
  t853 = (0x3fffff & v6644)
  t854 = extract<31:24>(v6683)
  t855 = extract<23:16>(v6683)
  t856 = extract<15:8>(v6683)
  t857 = extract<7:0>(v6683)
  t858 = (v6644 & 0xfffff)
  t859 = extract<31:24>(v6700)
  t860 = extract<23:16>(v6700)
  t861 = extract<15:8>(v6700)
  t862 = extract<7:0>(v6700)
  t863 = (0xfffff & v6650)
  t864 = extract<63:56>(v6716)
  t865 = extract<55:48>(v6716)
  t866 = extract<47:40>(v6716)
  t867 = extract<39:32>(v6716)
  t868 = extract<31:24>(v6715)
  t869 = extract<23:16>(v6715)
  t870 = extract<15:8>(v6715)
  t871 = extract<63:56>(v6734)
  t872 = extract<55:48>(v6734)
  t873 = extract<47:40>(v6734)
  t874 = extract<39:32>(v6734)
  t875 = extract<31:24>(v6734)
  t876 = extract<23:16>(v6734)
  t877 = extract<15:8>(v6734)
  t878 = (v6762 - v6769)
  t879 = (v6839 - v6846)
  t880 = (extract<31:0>(v6858) & extract<31:0>(v6786))
  t881 = extract<31:24>(v6860)
  t882 = extract<23:16>(v6860)
  t883 = extract<15:8>(v6860)
  t884 = extract<7:0>(v6860)
  t885 = (v6928 - v6935)
  t886 = extract<31:0>(v6952)
  t887 = ((v6950 == 1) ? 0x1 : 0x0)
  t888 = extract<63:56>(v7119)
  t889 = extract<55:48>(v7119)
  t890 = extract<47:40>(v7119)
  t891 = extract<39:32>(v7119)
  t892 = extract<31:24>(v7119)
  t893 = extract<23:16>(v7119)
  t894 = extract<15:8>(v7119)
  t895 = extract<63:56>(v7159)
  t896 = extract<55:48>(v7159)
  t897 = extract<47:40>(v7159)
  t898 = extract<39:32>(v7159)
  t899 = extract<31:24>(v7159)
  t900 = extract<23:16>(v7159)
  t901 = extract<15:8>(v7159)
  t902 = (v6860 & v6954)
  t903 = extract<63:56>(v7182)
  t904 = extract<55:48>(v7182)
  t905 = extract<47:40>(v7182)
  t906 = extract<39:32>(v7182)
  t907 = extract<31:24>(v7181)
  t908 = extract<23:16>(v7181)
  t909 = extract<15:8>(v7181)
  t910 = extract<63:56>(v7340)
  t911 = extract<55:48>(v7340)
  t912 = extract<47:40>(v7340)
  t913 = extract<39:32>(v7340)
  t914 = extract<31:24>(v7340)
  t915 = extract<23:16>(v7340)
  t916 = extract<15:8>(v7340)
  t917 = (0x1 & ((v7262 == 1) ? 0x1 : 0x0))
  t918 = zext<?>(v7402)
  t919 = (extract<31:0>(v7360) & v7403)
  t920 = extract<63:56>(v7407)
  t921 = extract<55:48>(v7407)
  t922 = extract<47:40>(v7407)
  t923 = extract<39:32>(v7407)
  t924 = extract<31:24>(v7406)
  t925 = extract<23:16>(v7406)
  t926 = extract<15:8>(v7406)
  t927 = extract<63:56>(v7436)
  t928 = extract<55:48>(v7436)
  t929 = extract<47:40>(v7436)
  t930 = extract<39:32>(v7436)
  t931 = extract<31:24>(v7436)
  t932 = extract<23:16>(v7436)
  t933 = extract<15:8>(v7436)
  t934 = extract<63:56>(v7892)
  t935 = extract<55:48>(v7892)
  t936 = extract<47:40>(v7892)
  t937 = extract<39:32>(v7892)
  t938 = extract<31:24>(v7892)
  t939 = extract<23:16>(v7892)
  t940 = extract<15:8>(v7892)
  t941 = extract<63:56>(v8737)
  t942 = extract<55:48>(v8737)
  t943 = extract<47:40>(v8737)
  t944 = extract<39:32>(v8737)
  t945 = extract<31:24>(v8737)
  t946 = extract<23:16>(v8737)
  t947 = extract<15:8>(v8737)
  t948 = extract<63:56>(v9077)
  t949 = extract<55:48>(v9077)
  t950 = extract<47:40>(v9077)
  t951 = extract<39:32>(v9077)
  t952 = extract<31:24>(v9077)
  t953 = extract<23:16>(v9077)
  t954 = extract<15:8>(v9077)
  t955 = extract<63:56>(v9206)
  t956 = extract<55:48>(v9206)
  t957 = extract<47:40>(v9206)
  t958 = extract<39:32>(v9206)
  t959 = extract<31:24>(v9206)
  t960 = extract<23:16>(v9206)
  t961 = extract<15:8>(v9206)
  t962 = (v9225 >> 0x2)
  t963 = (v9228 * 0x4b9)
  t964 = (v6443 * 0x73e)
  t965 = (v9241 + v9236)
  t966 = (v6586 * 0x2ce)
  t967 = (v9255 + v9246)
  t968 = (v6601 >> 0xb)
  t969 = (v9271 + v9260)
  t970 = (v6564 >> 0xb)
  t971 = (v9292 + v9279)
  t972 = (v6683 >> 0x14)
  t973 = (v6623 - v6668)
  t974 = (v6683 - v6668)
  t975 = ((extract<31:0>(v9340) + v9300) + zext<?>(v9361))
  t976 = (v6715 - v6700)
  t977 = extract<31:0>((v9386 + (v9368 * 0x4)))
  t978 = (v9404 << 0x14)
  t979 = (v9407 + v6715)
  t980 = (v9415 + 0x23c00000)
  t981 = extract<63:56>(v9942)
  t982 = extract<55:48>(v9942)
  t983 = extract<47:40>(v9942)
  t984 = extract<39:32>(v9942)
  t985 = extract<31:24>(v9942)
  t986 = extract<23:16>(v9942)
  t987 = extract<15:8>(v9942)
  t988 = extract<63:56>(v8983)
  t989 = extract<55:48>(v8983)
  t990 = extract<47:40>(v8983)
  t991 = extract<39:32>(v8983)
  t992 = extract<31:24>(v8983)
  t993 = extract<23:16>(v8983)
  t994 = extract<15:8>(v8983)
  t995 = extract<63:56>(v9966)
  t996 = extract<55:48>(v9966)
  t997 = extract<47:40>(v9966)
  t998 = extract<39:32>(v9966)
  t999 = extract<31:24>(v9966)
  t1000 = extract<23:16>(v9966)
  t1001 = extract<15:8>(v9966)
  t1002 = extract<63:56>(v9979)
  t1003 = extract<55:48>(v9979)
  t1004 = extract<47:40>(v9979)
  t1005 = extract<39:32>(v9979)
  t1006 = extract<31:24>(v9979)
  t1007 = extract<23:16>(v9979)
  t1008 = extract<15:8>(v9979)
  t1009 = extract<63:56>(v9819)
  t1010 = extract<55:48>(v9819)
  t1011 = extract<47:40>(v9819)
  t1012 = extract<39:32>(v9819)
  t1013 = extract<31:24>(v9819)
  t1014 = extract<23:16>(v9819)
  t1015 = extract<15:8>(v9819)
  t1016 = extract<63:56>(v9905)
  t1017 = extract<55:48>(v9905)
  t1018 = extract<47:40>(v9905)
  t1019 = extract<39:32>(v9905)
  t1020 = extract<31:24>(v9905)
  t1021 = extract<23:16>(v9905)
  t1022 = extract<15:8>(v9905)
  t1023 = (0x70 & extract<31:0>(v6952))
  t1024 = (v10027 & v6860)
  t1025 = ((v9938 == 0) ? 0x1 : 0x0)
  t1026 = zext<?>(v10050)
  t1027 = (v10051 & v10035)
  t1028 = extract<63:56>(v10300)
  t1029 = extract<55:48>(v10300)
  t1030 = extract<47:40>(v10300)
  t1031 = extract<39:32>(v10300)
  t1032 = extract<31:24>(v10300)
  t1033 = extract<23:16>(v10300)
  t1034 = extract<15:8>(v10300)
  t1035 = extract<63:56>(v10411)
  t1036 = extract<55:48>(v10411)
  t1037 = extract<47:40>(v10411)
  t1038 = extract<39:32>(v10411)
  t1039 = extract<31:24>(v10411)
  t1040 = extract<23:16>(v10411)
  t1041 = extract<15:8>(v10411)
  t1042 = extract<63:56>(v10574)
  t1043 = extract<55:48>(v10574)
  t1044 = extract<47:40>(v10574)
  t1045 = extract<39:32>(v10574)
  t1046 = extract<31:24>(v10574)
  t1047 = extract<23:16>(v10574)
  t1048 = extract<15:8>(v10574)
  t1049 = extract<7:0>(v10879)
  t1050 = (0x2 * extract<7:0>(v10879))
  t1051 = (0x3 * extract<7:0>(v10879))
  t1052 = (0x4 * extract<7:0>(v10879))
  t1053 = (0x5 * extract<7:0>(v10879))
  t1054 = (0x6 * extract<7:0>(v10879))
  t1055 = (0x7 * extract<7:0>(v10879))
  t1056 = (0x8 * extract<7:0>(v10879))
  t1057 = (0x9 * extract<7:0>(v10879))
  t1058 = (0xa * extract<7:0>(v10879))
  t1059 = (0xb * extract<7:0>(v10879))
  t1060 = (0xc * extract<7:0>(v10879))
  t1061 = (0xd * extract<7:0>(v10879))
  t1062 = (0xe * extract<7:0>(v10879))
  t1063 = (0xf * extract<7:0>(v10879))
  t1064 = (0x10 * extract<7:0>(v10879))
  t1065 = (0x11 * extract<7:0>(v10879))
  t1066 = (0x12 * extract<7:0>(v10879))
  t1067 = (0x13 * extract<7:0>(v10879))
  t1068 = (0x14 * extract<7:0>(v10879))
  t1069 = (0x15 * extract<7:0>(v10879))
  t1070 = (0x16 * extract<7:0>(v10879))
  t1071 = (0x17 * extract<7:0>(v10879))
  t1072 = (0x18 * extract<7:0>(v10879))
  t1073 = (0x19 * extract<7:0>(v10879))
  t1074 = (0x1a * extract<7:0>(v10879))
  t1075 = (0x1b * extract<7:0>(v10879))
  t1076 = (0x1c * extract<7:0>(v10879))
  t1077 = (0x1d * extract<7:0>(v10879))
  t1078 = (0x1e * extract<7:0>(v10879))
  t1079 = (0x1f * extract<7:0>(v10879))
  t1080 = (0x20 * extract<7:0>(v10879))
  t1081 = (0x21 * extract<7:0>(v10879))
  t1082 = (0x22 * extract<7:0>(v10879))
  t1083 = (0x23 * extract<7:0>(v10879))
  t1084 = (0x24 * extract<7:0>(v10879))
  t1085 = (0x25 * extract<7:0>(v10879))
  t1086 = (0x26 * extract<7:0>(v10879))
  t1087 = (0x27 * extract<7:0>(v10879))
  t1088 = (0x28 * extract<7:0>(v10879))
  t1089 = (0x29 * extract<7:0>(v10879))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f04c2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141158168: mov rbp, rsp
    rbp = v2770;

    // 0x141158172: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14115817d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141158186: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14115818e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1411581b4: mov rdx, rax
    rdx = v2850;

    // 0x1411581da: mov rbx, rdi
    rbx = v2889;

    // 0x1411581dd: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1411581f9: mov r14, rdi
    r14 = v2923;

    // 0x141158214: imul rdi, rsi
    rdi = v2864;

    // 0x141158227: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141158241: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141158249: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141158258: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141158267: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141158273: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141158282: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141158291: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1411582ae: mov rsi, r11
    rsi = v2983;

    // 0x1411583d8: mov rdi, r9
    rdi = v2818;

    // 0x1411583f8: add r10, rdi
    r10 = t1;

    // 0x14115840f: lea rcx, [rdx + rdi]
    rcx = t2;

    // 0x141158413: shr rdx, 0x23
    rdx = t3;

    // 0x141158421: and rcx, r8
    rcx = t4;

    // 0x141158427: adc edx, 0
    rdx = t5;

    // 0x14115842a: shl rdx, 0x23
    rdx = t6;

    // 0x14115842e: sub rcx, rax
    rcx = t7;

    // 0x141158431: add rcx, rdx
    rcx = t8;

    // 0x141158434: sub rcx, rsi
    rcx = v3557;

    // 0x141158473: mov r8, rcx
    r8 = v3639;

    // 0x141158497: imul rcx, r8
    rcx = v3673;

    // 0x1411584bb: lea rdx, [rsi + rax]
    rdx = v2850;

    // 0x1411584ce: mov rdx, rax
    rdx = v3748;

    // 0x1411584d4: sub rdx, rdi
    rdx = v3758;

    // 0x1411584e7: add rcx, rdi
    rcx = v3784;

    // 0x1411584ee: add rcx, rsi
    rcx = v3792;

    // 0x1411584fd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2998;

    // 0x141158504: mov r14, rcx
    r14 = v3825;

    // 0x14115850a: mov r15, rcx
    r15 = v3825;

    // 0x14115851b: mov rsi, rdi
    rsi = v3852;

    // 0x141158529: mov rdx, r9
    rdx = v3865;

    // 0x141158537: add rdx, r11
    rdx = v3878;

    // 0x14115853a: mov rbx, rdx
    rbx = v3882;

    // 0x14115853d: add rdx, rsi
    rdx = v3858;

    // 0x141158564: add r12, r12
    r12 = v3929;

    // 0x141158571: add rdx, r8
    rdx = v3944;

    // 0x141158574: mov r10, rdx
    r10 = v3946;

    // 0x141158577: sub rdx, r12
    rdx = v3946;

    // 0x141158592: mov r14, rcx
    r14 = v3825;

    // 0x1411585c4: mov r12, rsi
    r12 = v3909;

    // 0x141158616: mov rdx, r12
    rdx = v4182;

    // 0x141158629: mov r9, qword ptr [rbp - 0x18]
    r9 = v3639;

    // 0x14115862d: imul rsi, r9
    rsi = v4212;

    // 0x141158671: add rdx, r8
    rdx = v4290;

    // 0x14115869c: imul rdx, r9
    rdx = v4340;

    // 0x1411586b4: imul r9, qword ptr [rbp - 0x68]
    r9 = t9;

    // 0x1411586cc: lea eax, [rdx + r9]
    rax = t10;

    // 0x1411586d0: mov r8, rdx
    r8 = v4387;

    // 0x1411586d3: mov edx, eax
    rdx = t10;

    // 0x1411586d5: sub eax, esi
    rax = t10;

    // 0x1411586d7: sub eax, esi
    rax = t10;

    // 0x1411586d9: mov rdi, r9
    rdi = v4381;

    // 0x1411586dc: mov r15, r9
    r15 = v4381;

    // 0x1411586df: shr rdi, 0x1c
    rdi = t11;

    // 0x1411586e3: mov r9, r8
    r9 = v4403;

    // 0x1411586e6: mov r14, r8
    r14 = v4403;

    // 0x1411586f4: lea ecx, [rdi + r9]
    rcx = t12;

    // 0x1411586fe: mov r10d, ecx
    r10 = t12;

    // 0x141158701: sub cl, r9b
    rcx = t13;

    // 0x141158704: mov ebx, ecx
    rbx = t14;

    // 0x141158706: and bl, 1
    rbx = t15;

    // 0x141158709: add bl, bl
    rbx = t16;

    // 0x14115870b: mov r11d, ecx
    r11 = t17;

    // 0x14115870e: sub r11b, bl
    r11 = t18;

    // 0x141158717: mov r12, r15
    r12 = v4425;

    // 0x14115871e: mov ebx, r12d
    rbx = t19;

    // 0x141158721: and ebx, r9d
    rbx = t20;

    // 0x141158724: and edx, r9d
    rdx = t21;

    // 0x141158727: mov edi, eax
    rdi = t10;

    // 0x141158729: and edi, r9d
    rdi = t22;

    // 0x141158730: and r10b, 7
    r10 = t23;

    // 0x141158734: mov r15d, ecx
    r15 = t24;

    // 0x141158737: and r15b, 7
    r15 = t25;

    // 0x14115873b: lea r9d, [r11 - 1]
    r9 = t26;

    // 0x14115873f: and r9b, 7
    r9 = t27;

    // 0x141158743: shr r12d, 0x1f
    r12 = t28;

    // 0x141158755: adc r14b, r12b
    r14 = t29;

    // 0x14115875b: sbb r14b, r13b
    r14 = t29;

    // 0x14115875e: inc cl
    rcx = t30;

    // 0x141158760: and cl, 7
    rcx = t31;

    // 0x141158766: seta r10b
    r10 = t32;

    // 0x14115876a: lea r15d, [r11 + 6]
    r15 = t33;

    // 0x14115876e: and r15b, 7
    r15 = t34;

    // 0x141158776: setne r8b
    r8 = t35;

    // 0x14115877a: lea r12d, [r14 + r14]
    r12 = t36;

    // 0x14115877e: and r12b, 2
    r12 = t37;

    // 0x141158782: inc r11b
    r11 = t38;

    // 0x141158785: and r11b, 7
    r11 = t39;

    // 0x14115878d: adc r10b, r14b
    r10 = t40;

    // 0x141158793: sbb r10b, 0
    r10 = t41;

    // 0x141158797: sub r10b, r12b
    r10 = t42;

    // 0x14115879d: seta r11b
    r11 = t43;

    // 0x1411587a1: lea r15d, [r10 + r8]
    r15 = t44;

    // 0x1411587a5: inc r10b
    r10 = t45;

    // 0x1411587a8: or r10b, 3
    r10 = t46;

    // 0x1411587ac: lea ecx, [r15 + 4]
    rcx = t47;

    // 0x1411587b0: mov r14d, ecx
    r14 = t47;

    // 0x1411587b3: sub cl, r11b
    rcx = t48;

    // 0x1411587b6: sub cl, r10b
    rcx = t49;

    // 0x1411587b9: mov r12d, ecx
    r12 = t50;

    // 0x1411587bc: shl cl, 3
    rcx = t51;

    // 0x1411587bf: or cl, r9b
    rcx = t52;

    // 0x1411587c2: and r14b, 7
    r14 = t53;

    // 0x1411587c6: and r12b, 7
    r12 = t54;

    // 0x1411587ca: not r15b
    r15 = t55;

    // 0x1411587d1: sete r9b
    r9 = t56;

    // 0x1411587d5: and r9b, r8b
    r9 = t57;

    // 0x1411587dc: setb r8b
    r8 = t58;

    // 0x1411587e0: or r8b, r9b
    r8 = t59;

    // 0x1411587e3: add r10b, r11b
    r10 = t60;

    // 0x1411587e6: neg r10b
    r10 = t61;

    // 0x1411587ed: sete r9b
    r9 = t62;

    // 0x1411587f1: and r9b, r11b
    r9 = t63;

    // 0x1411587f7: seta r11b
    r11 = t64;

    // 0x1411587fb: mov r10, qword ptr [rbp - 0x58]
    r10 = v4425;

    // 0x1411587ff: mov r14d, r10d
    r14 = t65;

    // 0x141158802: shr r14d, 0x14
    r14 = t66;

    // 0x141158806: mov r10, qword ptr [rbp - 0x60]
    r10 = v4403;

    // 0x14115880e: add r10d, r14d
    r10 = t66;

    // 0x141158814: sub r10d, esi
    r10 = t66;

    // 0x141158817: or r11b, r9b
    r11 = t67;

    // 0x14115881a: sub r8b, r11b
    r8 = t68;

    // 0x14115881d: shl r8b, 6
    r8 = t69;

    // 0x141158821: and cl, 0x3f
    rcx = t70;

    // 0x141158824: or cl, r8b
    rcx = t71;

    // 0x14115882d: mov r8d, eax
    r8 = t10;

    // 0x141158830: and r8d, r9d
    r8 = t72;

    // 0x141158833: add r8d, r8d
    r8 = t73;

    // 0x14115883b: lea r11d, [rax + rsi]
    r11 = t74;

    // 0x141158845: and r11d, r14d
    r11 = t75;

    // 0x141158848: neg r8d
    r8 = t76;

    // 0x14115884d: adc r10w, 0
    r10 = t77;

    // 0x141158852: mov ebx, edi
    rbx = t22;

    // 0x141158854: shr ebx, 0x13
    rbx = t78;

    // 0x141158859: lea r8d, [rax + r8 + 0xc4f8b]
    r8 = t79;

    // 0x141158861: sbb r10w, 0
    r10 = t77;

    // 0x141158866: lea edi, [rbx + r10*2]
    rdi = t80;

    // 0x14115886f: mov ebx, edi
    rbx = t80;

    // 0x141158871: and ebx, edx
    rbx = t81;

    // 0x141158873: and r8d, r14d
    r8 = t82;

    // 0x141158879: adc bx, 0
    rbx = t83;

    // 0x141158880: mov r11d, r10d
    r11 = t84;

    // 0x141158883: adc r11w, 0
    r11 = t85;

    // 0x141158888: sub r11d, ebx
    r11 = t86;

    // 0x14115888b: shl r11d, 0x14
    r11 = t87;

    // 0x14115888f: add r11d, r8d
    r11 = t88;

    // 0x141158892: add r11d, 0x97e00000
    r11 = t89;

    // 0x141158899: shr r11d, cl
    r11 = t90;

    // 0x14115889c: lea r8d, [r11 + rax]
    r8 = t91;

    // 0x1411588a0: and eax, r11d
    rax = t92;

    // 0x1411588a3: add eax, eax
    rax = t93;

    // 0x1411588a5: mov ebx, r8d
    rbx = t91;

    // 0x1411588a8: sub r8d, eax
    r8 = t94;

    // 0x1411588ab: mov ecx, r11d
    rcx = t90;

    // 0x1411588ae: shr ecx, 0x14
    rcx = t95;

    // 0x1411588b1: add ecx, r10d
    rcx = t96;

    // 0x1411588b4: mov eax, r11d
    rax = t90;

    // 0x1411588b7: shr r11d, 0x13
    r11 = t97;

    // 0x1411588bb: and r11d, edi
    r11 = t98;

    // 0x1411588be: sub ecx, r11d
    rcx = t99;

    // 0x1411588c6: and eax, edi
    rax = t100;

    // 0x1411588c8: and ebx, edi
    rbx = t101;

    // 0x1411588ca: and r9d, r8d
    r9 = t102;

    // 0x1411588cd: add esi, r8d
    rsi = t103;

    // 0x1411588d0: mov r10d, r8d
    r10 = t94;

    // 0x1411588d3: and r10d, edi
    r10 = t104;

    // 0x1411588d6: add r9d, r9d
    r9 = t105;

    // 0x1411588d9: and esi, edi
    rsi = t106;

    // 0x1411588e1: neg r9d
    r9 = t107;

    // 0x1411588e6: adc cx, 0
    rcx = t108;

    // 0x1411588ea: lea edi, [r8 + r9]
    rdi = t109;

    // 0x1411588ee: add edi, 0xc4f8b
    rdi = t110;

    // 0x1411588f4: mov eax, r10d
    rax = t104;

    // 0x1411588f7: shr eax, 0x13
    rax = t111;

    // 0x1411588fd: sbb cx, 0
    rcx = t112;

    // 0x141158901: lea eax, [rax + rcx*2]
    rax = t113;

    // 0x141158904: and eax, edx
    rax = t114;

    // 0x141158906: and edi, r14d
    rdi = t115;

    // 0x14115890b: adc ax, 0
    rax = t116;

    // 0x141158912: adc cx, 0
    rcx = t117;

    // 0x141158916: sub ecx, eax
    rcx = t118;

    // 0x141158918: add ecx, 0x97e
    rcx = t119;

    // 0x14115891e: mov eax, ecx
    rax = t119;

    // 0x141158920: shl ecx, 0x14
    rcx = t120;

    // 0x141158923: or ecx, edi
    rcx = t121;

    // 0x14115892a: and eax, edx
    rax = t122;

    // 0x141158938: mov edx, ecx
    rdx = t121;

    // 0x14115893a: and edx, esi
    rdx = t123;

    // 0x14115893c: shr edx, 0xb
    rdx = t124;

    // 0x14115893f: shr eax, 2
    rax = t125;

    // 0x141158942: imul eax, eax, 0x597
    rax = t126;

    // 0x141158948: mov esi, edx
    rsi = t124;

    // 0x14115894a: shl esi, 0xa
    rsi = t127;

    // 0x14115894d: lea esi, [rsi + rdx*4]
    rsi = t128;

    // 0x141158950: add esi, eax
    rsi = t129;

    // 0x141158957: and ecx, eax
    rcx = t130;

    // 0x141158959: mov eax, ecx
    rax = t130;

    // 0x14115895b: shl eax, 0xa
    rax = t131;

    // 0x14115895e: lea eax, [rax + rcx*4]
    rax = t132;

    // 0x141158961: mov ebx, eax
    rbx = t132;

    // 0x141158963: shr eax, 0xb
    rax = t133;

    // 0x141158966: imul edi, ecx, 0x4b
    rdi = t134;

    // 0x141158969: add eax, edi
    rax = t135;

    // 0x14115896b: add eax, esi
    rax = t136;

    // 0x14115896d: imul edi, edx, 0x597
    rdi = t137;

    // 0x141158973: mov edx, edi
    rdx = t137;

    // 0x141158975: shr edi, 0xb
    rdi = t138;

    // 0x141158978: add edi, eax
    rdi = t139;

    // 0x14115897a: imul ecx, ecx, 0x597
    rcx = t140;

    // 0x141158980: shl ebx, 0xb
    rbx = t141;

    // 0x141158983: add ebx, ecx
    rbx = t142;

    // 0x141158985: shl edx, 0xb
    rdx = t143;

    // 0x141158988: add edx, ebx
    rdx = t144;

    // 0x14115898a: mov r9d, ebx
    r9 = t142;

    // 0x141158992: and r9d, eax
    r9 = t145;

    // 0x141158995: mov r10d, edx
    r10 = t144;

    // 0x141158998: and r10d, eax
    r10 = t146;

    // 0x14115899b: mov r11d, edx
    r11 = t144;

    // 0x14115899e: and r11d, r14d
    r11 = t147;

    // 0x1411589a7: lea ebx, [rdx + r8]
    rbx = t148;

    // 0x1411589ab: mov r12d, ebx
    r12 = t148;

    // 0x1411589ae: and r12d, r14d
    r12 = t149;

    // 0x1411589b1: mov eax, r12d
    rax = t149;

    // 0x1411589b4: shr eax, 7
    rax = t150;

    // 0x1411589b7: mov r14d, r10d
    r14 = t146;

    // 0x1411589ba: shr r14d, 0x14
    r14 = t151;

    // 0x1411589c4: seta r15b
    r15 = t152;

    // 0x1411589cb: adc r15d, edi
    r15 = t153;

    // 0x1411589d1: adc r14w, 0
    r14 = t154;

    // 0x1411589d6: lea r10d, [r14 + r15*4]
    r10 = t155;

    // 0x1411589df: lea r9d, [r10 + rcx]
    r9 = t156;

    // 0x1411589e3: mov edi, r9d
    rdi = t156;

    // 0x1411589e6: shl r9d, 0xd
    r9 = t157;

    // 0x1411589ea: add edx, eax
    rdx = t158;

    // 0x1411589ec: or eax, r9d
    rax = t159;

    // 0x1411589ef: and eax, ebx
    rax = t160;

    // 0x1411589f1: add edx, r8d
    rdx = t161;

    // 0x1411589f4: add edx, r9d
    rdx = t162;

    // 0x1411589f7: add eax, eax
    rax = t163;

    // 0x1411589f9: mov ebx, edx
    rbx = t162;

    // 0x1411589fb: sub ebx, eax
    rbx = t164;

    // 0x1411589fd: mov r13d, ebx
    r13 = t164;

    // 0x141158a00: and r13d, 0x3ff
    r13 = t165;

    // 0x141158a07: shl r13d, 9
    r13 = t166;

    // 0x141158a0b: mov r14d, ebx
    r14 = t164;

    // 0x141158a0e: shl r14d, 9
    r14 = t167;

    // 0x141158a12: and r14d, 0x80000
    r14 = t168;

    // 0x141158a19: mov r8d, r13d
    r8 = t166;

    // 0x141158a1c: and r8d, ebx
    r8 = t169;

    // 0x141158a1f: add r8d, r8d
    r8 = t170;

    // 0x141158a22: mov eax, ebx
    rax = t164;

    // 0x141158a24: lea esi, [r14 + r13]
    rsi = t171;

    // 0x141158a2b: add ebx, esi
    rbx = t172;

    // 0x141158a2d: mov r9d, ebx
    r9 = t172;

    // 0x141158a30: sub r9d, r8d
    r9 = t173;

    // 0x141158a33: and edi, 0xfff
    rdi = t174;

    // 0x141158a39: mov esi, edi
    rsi = t174;

    // 0x141158a3b: shr edi, 6
    rdi = t175;

    // 0x141158a3e: mov r8d, r12d
    r8 = t149;

    // 0x141158a41: shr r8d, 0x13
    r8 = t176;

    // 0x141158a45: lea r8d, [r8 + r10*2]
    r8 = t177;

    // 0x141158a49: add r8d, 0x54e
    r8 = t178;

    // 0x141158a50: and r8d, edi
    r8 = t179;

    // 0x141158a58: and eax, edi
    rax = t180;

    // 0x141158a5a: mov r11d, r9d
    r11 = t173;

    // 0x141158a5d: and r11d, edi
    r11 = t181;

    // 0x141158a60: mov edi, r11d
    rdi = t181;

    // 0x141158a63: shr edi, 0xd
    rdi = t182;

    // 0x141158a66: shr esi, 7
    rsi = t183;

    // 0x141158a6f: and edx, r15d
    rdx = t184;

    // 0x141158a7a: adc r8w, 0
    r8 = t185;

    // 0x141158a82: adc si, r10w
    rsi = t186;

    // 0x141158a86: sub esi, r8d
    rsi = t187;

    // 0x141158a89: and ebx, r15d
    rbx = t188;

    // 0x141158a8c: mov edx, eax
    rdx = t180;

    // 0x141158a8e: shr edx, 0xb
    rdx = t189;

    // 0x141158a91: add ecx, esi
    rcx = t190;

    // 0x141158a93: shl ecx, 9
    rcx = t191;

    // 0x141158a96: mov r8d, dword ptr [rbp - 0x50]
    r8 = t171;

    // 0x141158a9d: adc ecx, edx
    rcx = t192;

    // 0x141158a9f: shr eax, 0x13
    rax = t193;

    // 0x141158aa2: lea eax, [rax + rsi*2]
    rax = t194;

    // 0x141158aa5: add eax, 0x54e
    rax = t195;

    // 0x141158aaa: shr r14d, 0x13
    r14 = t196;

    // 0x141158aae: lea edx, [r14 + rcx*2]
    rdx = t197;

    // 0x141158ab2: and edx, eax
    rdx = t198;

    // 0x141158ab7: adc dx, 0
    rdx = t199;

    // 0x141158abe: adc si, 0
    rsi = t200;

    // 0x141158ac2: add esi, ecx
    rsi = t201;

    // 0x141158ac4: sub esi, edx
    rsi = t202;

    // 0x141158ac6: mov eax, esi
    rax = t202;

    // 0x141158ac8: mov r15, rsi
    r15 = v6226;

    // 0x141158acb: shl eax, 7
    rax = t203;

    // 0x141158ace: add eax, edi
    rax = t204;

    // 0x141158ad0: add eax, 0x15380
    rax = t205;

    // 0x141158ad5: mov ecx, eax
    rcx = t205;

    // 0x141158ad7: and ecx, 0x7ffff
    rcx = t206;

    // 0x141158add: and eax, r9d
    rax = t207;

    // 0x141158ae0: add ecx, r9d
    rcx = t208;

    // 0x141158ae3: add eax, eax
    rax = t209;

    // 0x141158ae5: mov edx, ecx
    rdx = t208;

    // 0x141158ae7: sub ecx, eax
    rcx = t210;

    // 0x141158aee: and edx, eax
    rdx = t211;

    // 0x141158af3: adc r15w, 0x2a7
    r15 = t212;

    // 0x141158af9: and ecx, eax
    rcx = t213;

    // 0x141158afd: sbb r15w, 0
    r15 = t214;

    // 0x141158b06: shl r15d, 0x14
    r15 = t215;

    // 0x141158b0a: or r15d, ecx
    r15 = t216;

    // 0x141158b17: mov r11, qword ptr [rbp - 0x30]
    r11 = v3011;

    // 0x141158b1b: mov rsi, r11
    rsi = v6391;

    // 0x141158b1e: xor rsi, rax
    rsi = t217;

    // 0x141158b21: imul rsi, rax
    rsi = t218;

    // 0x141158b25: mov rcx, rsi
    rcx = v6402;

    // 0x141158b28: shr rcx, 0x3c
    rcx = t219;

    // 0x141158b2c: mov rdx, rsi
    rdx = v6402;

    // 0x141158b2f: shr rdx, 0x20
    rdx = t220;

    // 0x141158b33: shr rdx, cl
    rdx = t221;

    // 0x141158b3b: and ebx, r15d
    rbx = t222;

    // 0x141158b43: and r15d, ecx
    r15 = t223;

    // 0x141158b46: xor rdx, rsi
    rdx = t224;

    // 0x141158b49: imul rdx, rax
    rdx = t225;

    // 0x141158b57: mov rdi, r11
    rdi = v6391;

    // 0x141158b5a: xor rdi, rax
    rdi = t226;

    // 0x141158b5d: imul rdi, rax
    rdi = t227;

    // 0x141158b61: mov rcx, rdi
    rcx = v6473;

    // 0x141158b64: shr rcx, 0x3c
    rcx = t228;

    // 0x141158b68: mov r10, rdi
    r10 = v6473;

    // 0x141158b6b: shr r10, 0x20
    r10 = t229;

    // 0x141158b6f: shr r10, cl
    r10 = t230;

    // 0x141158b7c: mov r9, r11
    r9 = v6391;

    // 0x141158b7f: xor r9, r8
    r9 = t231;

    // 0x141158b82: imul r9, r8
    r9 = t232;

    // 0x141158b86: mov rcx, r9
    rcx = v6513;

    // 0x141158b89: shr rcx, 0x3c
    rcx = t233;

    // 0x141158b8d: mov rsi, r9
    rsi = v6513;

    // 0x141158b90: shr rsi, 0x20
    rsi = t234;

    // 0x141158b94: shr rsi, cl
    rsi = t235;

    // 0x141158b97: xor r10, rdi
    r10 = t236;

    // 0x141158b9a: imul r10, rax
    r10 = t237;

    // 0x141158b9e: xor rsi, r9
    rsi = t238;

    // 0x141158ba1: imul rsi, r8
    rsi = t239;

    // 0x141158ba5: imul eax, r15d, 0x2ce
    rax = t240;

    // 0x141158bb2: shl eax, 0xb
    rax = t241;

    // 0x141158bb5: mov ecx, ebx
    rcx = t222;

    // 0x141158bb7: shr ecx, 0xb
    rcx = t242;

    // 0x141158bc0: imul edi, ecx, 0x4b9
    rdi = t243;

    // 0x141158bcc: mov ecx, edi
    rcx = t243;

    // 0x141158bce: shl ecx, 0xb
    rcx = t244;

    // 0x141158bd1: imul edi, r15d, 0x4b9
    rdi = t245;

    // 0x141158bde: add ecx, edi
    rcx = t246;

    // 0x141158be0: lea ebx, [rcx + rax]
    rbx = t247;

    // 0x141158be3: lea edi, [rax + rcx]
    rdi = t248;

    // 0x141158be6: add edi, 0xbb77f
    rdi = t249;

    // 0x141158bf7: and ecx, eax
    rcx = t250;

    // 0x141158bff: and eax, ebx
    rax = t251;

    // 0x141158c0c: and ebx, eax
    rbx = t252;

    // 0x141158c14: and eax, edi
    rax = t253;

    // 0x141158c1d: xor r10, rdx
    r10 = t254;

    // 0x141158c31: add rax, r10
    rax = t255;

    // 0x141158c34: xor rsi, rdx
    rsi = t256;

    // 0x141158c46: sete dil
    rdi = t257;

    // 0x141158c54: mov r8, r11
    r8 = v6391;

    // 0x141158c57: xor r8, rsi
    r8 = t258;

    // 0x141158c5a: imul r8, rsi
    r8 = t259;

    // 0x141158c5e: mov rcx, r8
    rcx = v6799;

    // 0x141158c61: shr rcx, 0x3c
    rcx = t260;

    // 0x141158c65: mov r9, r8
    r9 = v6799;

    // 0x141158c68: shr r9, 0x20
    r9 = t261;

    // 0x141158c6c: shr r9, cl
    r9 = t262;

    // 0x141158c6f: xor r9, r8
    r9 = t263;

    // 0x141158c72: imul r9, rsi
    r9 = t264;

    // 0x141158c76: xor r9, rdx
    r9 = t265;

    // 0x141158c8b: sete cl
    rcx = t266;

    // 0x141158c8e: and ecx, edi
    rcx = t267;

    // 0x141158c90: mov ebx, ecx
    rbx = t267;

    // 0x141158ca2: mov r8, r11
    r8 = v6391;

    // 0x141158ca5: xor r8, rsi
    r8 = t268;

    // 0x141158ca8: imul r8, rsi
    r8 = t269;

    // 0x141158cac: mov rcx, r8
    rcx = v6888;

    // 0x141158caf: shr rcx, 0x3c
    rcx = t270;

    // 0x141158cb3: mov rdi, r8
    rdi = v6888;

    // 0x141158cb6: shr rdi, 0x20
    rdi = t271;

    // 0x141158cba: shr rdi, cl
    rdi = t272;

    // 0x141158cbd: xor rdi, r8
    rdi = t273;

    // 0x141158cc0: imul rdi, rsi
    rdi = t274;

    // 0x141158cc4: xor rdi, rdx
    rdi = t275;

    // 0x141158cd6: sete dl
    rdx = t276;

    // 0x141158cd9: mov r11d, edx
    r11 = t277;

    // 0x141158cec: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3037;

    // 0x141158cf3: mov rdi, r10
    rdi = v6966;

    // 0x141158cf6: xor rdi, rsi
    rdi = t278;

    // 0x141158cf9: imul rdi, rsi
    rdi = t279;

    // 0x141158cfd: mov rcx, rdi
    rcx = v6977;

    // 0x141158d00: shr rcx, 0x3c
    rcx = t280;

    // 0x141158d04: mov rdx, rdi
    rdx = v6977;

    // 0x141158d07: shr rdx, 0x20
    rdx = t281;

    // 0x141158d0b: shr rdx, cl
    rdx = t282;

    // 0x141158d0e: xor rdx, rdi
    rdx = t283;

    // 0x141158d1b: mov r9, r10
    r9 = v6966;

    // 0x141158d1e: xor r9, r8
    r9 = t284;

    // 0x141158d21: imul r9, r8
    r9 = t285;

    // 0x141158d25: mov rcx, r9
    rcx = v7024;

    // 0x141158d28: shr rcx, 0x3c
    rcx = t286;

    // 0x141158d2c: mov rdi, r9
    rdi = v7024;

    // 0x141158d2f: shr rdi, 0x20
    rdi = t287;

    // 0x141158d33: shr rdi, cl
    rdi = t288;

    // 0x141158d36: imul rdx, rsi
    rdx = t289;

    // 0x141158d3a: xor rdi, r9
    rdi = t290;

    // 0x141158d3d: imul rdi, r8
    rdi = t291;

    // 0x141158d41: xor rdi, rdx
    rdi = t292;

    // 0x141158d4e: mov r8, r10
    r8 = v6966;

    // 0x141158d51: mov r14, r10
    r14 = v6966;

    // 0x141158d54: xor r8, rsi
    r8 = t293;

    // 0x141158d57: imul r8, rsi
    r8 = t294;

    // 0x141158d5b: mov rcx, r8
    rcx = v7088;

    // 0x141158d5e: shr rcx, 0x3c
    rcx = t295;

    // 0x141158d62: mov r9, r8
    r9 = v7088;

    // 0x141158d65: shr r9, 0x20
    r9 = t296;

    // 0x141158d69: shr r9, cl
    r9 = t297;

    // 0x141158d76: xor rcx, rdi
    rcx = t298;

    // 0x141158d79: mov r12, rcx
    r12 = v7119;

    // 0x141158d83: xor r9, r8
    r9 = t299;

    // 0x141158d86: imul r9, rsi
    r9 = t300;

    // 0x141158d8a: xor r9, rdx
    r9 = t301;

    // 0x141158d97: xor rcx, r9
    rcx = t302;

    // 0x141158d9a: mov r8, rcx
    r8 = v7159;

    // 0x141158da4: mov ecx, ebx
    rcx = t267;

    // 0x141158da6: and ecx, r11d
    rcx = t303;

    // 0x141158dad: imul rax, rcx
    rax = t304;

    // 0x141158db1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2820;

    // 0x141158dbf: mov r10, qword ptr [rbp - 0x18]
    r10 = v3639;

    // 0x141158dd7: sub rsi, rax
    rsi = t305;

    // 0x141158dda: imul rsi, rdi
    rsi = v7243;

    // 0x141158dde: mov rcx, r12
    rcx = v7126;

    // 0x141158de1: or rcx, r8
    rcx = t306;

    // 0x141158de4: sete bl
    rbx = t307;

    // 0x141158df1: mov r8, r14
    r8 = v7079;

    // 0x141158df4: xor r8, rdi
    r8 = t308;

    // 0x141158df7: imul r8, rdi
    r8 = t309;

    // 0x141158dfb: mov rcx, r8
    rcx = v7277;

    // 0x141158dfe: shr rcx, 0x3c
    rcx = t310;

    // 0x141158e02: mov r9, r8
    r9 = v7277;

    // 0x141158e05: shr r9, 0x20
    r9 = t311;

    // 0x141158e09: shr r9, cl
    r9 = t312;

    // 0x141158e0c: xor r9, r8
    r9 = t313;

    // 0x141158e0f: imul r9, rdi
    r9 = t314;

    // 0x141158e13: and r10b, bl
    r10 = t315;

    // 0x141158e16: xor r9, rdx
    r9 = t316;

    // 0x141158e25: xor rdi, r9
    rdi = t317;

    // 0x141158e2f: sete cl
    rcx = t318;

    // 0x141158e32: mov r9, rcx
    r9 = v7358;

    // 0x141158e3f: mov r8, r14
    r8 = v7079;

    // 0x141158e42: xor r8, rdi
    r8 = t319;

    // 0x141158e45: imul r8, rdi
    r8 = t320;

    // 0x141158e49: mov rcx, r8
    rcx = v7373;

    // 0x141158e4c: shr rcx, 0x3c
    rcx = t321;

    // 0x141158e50: mov r11, r8
    r11 = v7373;

    // 0x141158e53: shr r11, 0x20
    r11 = t322;

    // 0x141158e57: shr r11, cl
    r11 = t323;

    // 0x141158e5a: movzx ecx, r10b
    rcx = t324;

    // 0x141158e5e: and r9d, ecx
    r9 = t325;

    // 0x141158e65: xor r11, r8
    r11 = t326;

    // 0x141158e68: imul r11, rdi
    r11 = t327;

    // 0x141158e6c: xor r11, rdx
    r11 = t328;

    // 0x141158e76: add rsi, rax
    rsi = t329;

    // 0x141158e79: mov rax, r11
    rax = v7436;

    // 0x141158e7c: sub rax, rsi
    rax = t330;

    // 0x141158e89: add r13, rax
    r13 = t331;

    // 0x141158e8c: imul r13, r9
    r13 = t332;

    // 0x141158e90: add r13, rsi
    r13 = t333;

    // 0x141158e9d: mov rax, qword ptr [rbp - 0x70]
    rax = v2893;

    // 0x141158ea1: mov rdi, rax
    rdi = v7496;

    // 0x141158ea4: xor rdi, rdx
    rdi = t334;

    // 0x141158ea7: imul rdi, rdx
    rdi = t335;

    // 0x141158eab: mov rcx, rdi
    rcx = v7507;

    // 0x141158eae: shr rcx, 0x3c
    rcx = t336;

    // 0x141158eb2: mov rsi, rdi
    rsi = v7507;

    // 0x141158eb5: shr rsi, 0x20
    rsi = t337;

    // 0x141158eb9: shr rsi, cl
    rsi = t338;

    // 0x141158ec6: mov r9, rax
    r9 = v7496;

    // 0x141158ec9: mov r10, rax
    r10 = v7496;

    // 0x141158ecc: xor r9, r8
    r9 = t339;

    // 0x141158ecf: imul r9, r8
    r9 = t340;

    // 0x141158ed3: mov rcx, r9
    rcx = v7549;

    // 0x141158ed6: shr rcx, 0x3c
    rcx = t341;

    // 0x141158eda: mov rax, r9
    rax = v7549;

    // 0x141158edd: shr rax, 0x20
    rax = t342;

    // 0x141158ee1: shr rax, cl
    rax = t343;

    // 0x141158ee4: xor rsi, rdi
    rsi = t344;

    // 0x141158ee7: imul rsi, rdx
    rsi = t345;

    // 0x141158eeb: xor rax, r9
    rax = t346;

    // 0x141158eee: imul rax, r8
    rax = t347;

    // 0x141158ef2: xor rsi, rax
    rsi = t348;

    // 0x141158eff: xor rdx, rsi
    rdx = t349;

    // 0x141158f0c: mov rdi, r10
    rdi = v7540;

    // 0x141158f0f: xor rdi, rsi
    rdi = t350;

    // 0x141158f12: imul rdi, rsi
    rdi = t351;

    // 0x141158f16: mov rcx, rdi
    rcx = v7627;

    // 0x141158f19: shr rcx, 0x3c
    rcx = t352;

    // 0x141158f1d: mov r8, rdi
    r8 = v7627;

    // 0x141158f20: shr r8, 0x20
    r8 = t353;

    // 0x141158f24: shr r8, cl
    r8 = t354;

    // 0x141158f27: xor r8, rdi
    r8 = t355;

    // 0x141158f2a: imul r8, rsi
    r8 = t356;

    // 0x141158f2e: xor r8, rax
    r8 = t357;

    // 0x141158f3b: xor rsi, r8
    rsi = t358;

    // 0x141158f48: mov r8, r10
    r8 = v7540;

    // 0x141158f4b: mov r11, r10
    r11 = v7540;

    // 0x141158f4e: xor r8, rdi
    r8 = t359;

    // 0x141158f51: imul r8, rdi
    r8 = t360;

    // 0x141158f55: mov rcx, r8
    rcx = v7696;

    // 0x141158f58: shr rcx, 0x3c
    rcx = t361;

    // 0x141158f5c: mov r9, r8
    r9 = v7696;

    // 0x141158f5f: shr r9, 0x20
    r9 = t362;

    // 0x141158f63: shr r9, cl
    r9 = t363;

    // 0x141158f66: or rsi, rdx
    rsi = t364;

    // 0x141158f69: xor r9, r8
    r9 = t365;

    // 0x141158f6c: imul r9, rdi
    r9 = t366;

    // 0x141158f70: xor r9, rax
    r9 = t367;

    // 0x141158f7d: xor rcx, r9
    rcx = t368;

    // 0x141158f80: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2925;

    // 0x141158f86: mov r10, qword ptr [rbp - 0x38]
    r10 = v2820;

    // 0x141158f97: sub r8, r13
    r8 = t369;

    // 0x141158fa5: mov rbx, r8
    rbx = v7795;

    // 0x141158fab: or rcx, rsi
    rcx = t370;

    // 0x141158fae: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3584;

    // 0x141158fb2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3720;

    // 0x141158fba: sete r8b
    r8 = t371;

    // 0x141158fc8: mov rsi, r11
    rsi = v7687;

    // 0x141158fcb: xor rsi, rdx
    rsi = t372;

    // 0x141158fce: imul rsi, rdx
    rsi = t373;

    // 0x141158fd2: mov rcx, rsi
    rcx = v7834;

    // 0x141158fd5: shr rcx, 0x3c
    rcx = t374;

    // 0x141158fd9: mov r9, rsi
    r9 = v7834;

    // 0x141158fdc: shr r9, 0x20
    r9 = t375;

    // 0x141158fe0: shr r9, cl
    r9 = t376;

    // 0x141158fea: xor r9, rsi
    r9 = t377;

    // 0x141158fed: imul r9, rdx
    r9 = t378;

    // 0x141158ff1: xor r9, rax
    r9 = t379;

    // 0x141158ffb: mov rax, r9
    rax = v7892;

    // 0x141158ffe: sub rax, r13
    rax = t380;

    // 0x141159001: sub rax, rbx
    rax = v7912;

    // 0x141159004: mov rsi, rbx
    rsi = v7799;

    // 0x141159018: mov rdi, r14
    rdi = v7819;

    // 0x14115901b: xor rdi, rdx
    rdi = v7941;

    // 0x141159022: mov rcx, rdi
    rcx = v7952;

    // 0x141159029: mov r11, rdi
    r11 = v7952;

    // 0x14115903d: add r12, rax
    r12 = t381;

    // 0x141159051: mov rdx, r14
    rdx = v7819;

    // 0x141159054: mov rdi, r14
    rdi = v7819;

    // 0x141159057: xor rdx, rax
    rdx = v8002;

    // 0x14115905e: mov rcx, rdx
    rcx = v8015;

    // 0x141159065: mov rbx, rdx
    rbx = v8015;

    // 0x14115907a: mov rax, qword ptr [rbp - 0x20]
    rax = v2891;

    // 0x141159085: add r14, r13
    r14 = v7486;

    // 0x141159092: sub r9, r14
    r9 = t382;

    // 0x141159095: add r9, 0x56553
    r9 = t383;

    // 0x1411590c5: mov rdx, rdi
    rdx = v8006;

    // 0x1411590c8: mov r10, rdi
    r10 = v8006;

    // 0x1411590cf: xor rdx, rax
    rdx = v8134;

    // 0x1411590d6: mov rcx, rdx
    rcx = v8158;

    // 0x1411590dd: mov rbx, rdx
    rbx = v8158;

    // 0x14115910c: xor r10, rax
    r10 = v8219;

    // 0x141159113: mov rcx, r10
    rcx = v8228;

    // 0x14115911a: mov rdx, r10
    rdx = v8228;

    // 0x14115914a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2956;

    // 0x141159151: mov r10, r8
    r10 = v8296;

    // 0x14115915b: mov rcx, r10
    rcx = v8307;

    // 0x141159162: mov rsi, r10
    rsi = v8307;

    // 0x14115917d: mov rdx, r8
    rdx = v8296;

    // 0x141159187: mov rcx, rdx
    rcx = v8358;

    // 0x14115918e: mov rdi, rdx
    rdi = v8358;

    // 0x1411591ac: mov rax, r8
    rax = v8296;

    // 0x1411591b6: mov rcx, rax
    rcx = v8416;

    // 0x1411591bd: mov r10, rax
    r10 = v8416;

    // 0x1411591ff: mov rcx, r8
    rcx = v8497;

    // 0x141159206: mov r10, r8
    r10 = v8497;

    // 0x141159245: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8006;

    // 0x141159249: xor rdx, rax
    rdx = v8592;

    // 0x141159250: mov rcx, rdx
    rcx = v8603;

    // 0x141159257: mov rsi, rdx
    rsi = v8603;

    // 0x14115926f: mov rax, rsi
    rax = v8643;

    // 0x141159272: sub rax, r13
    rax = t384;

    // 0x141159275: sub rax, qword ptr [rbp - 0xf0]
    rax = v8663;

    // 0x14115927c: sub rax, r12
    rax = v8671;

    // 0x14115927f: sub rax, r9
    rax = v8679;

    // 0x14115928c: add rcx, rax
    rcx = t385;

    // 0x14115928f: add r14, qword ptr [rbp - 0xe8]
    r14 = t386;

    // 0x141159296: add r14, r9
    r14 = v8705;

    // 0x1411592a3: add rax, r14
    rax = t387;

    // 0x1411592aa: mov r14, rbx
    r14 = v8585;

    // 0x1411592ad: add rax, rcx
    rax = v8723;

    // 0x1411592be: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2820;

    // 0x1411592dc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2805;

    // 0x1411592e0: mov rdi, rcx
    rdi = v8779;

    // 0x1411592e3: imul rdi, rbx
    rdi = t388;

    // 0x1411592ea: imul rbx, rcx
    rbx = t389;

    // 0x1411592f6: mov r8, qword ptr [rbp - 0x150]
    r8 = v3054;

    // 0x1411592fd: mov rsi, r8
    rsi = v8815;

    // 0x141159303: add rdx, rdi
    rdx = t390;

    // 0x141159306: add rsi, rdi
    rsi = v8783;

    // 0x141159309: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7223;

    // 0x141159310: imul rdx, r13
    rdx = v8826;

    // 0x141159314: mov rax, qword ptr [rbp - 0x58]
    rax = v4425;

    // 0x141159318: add rax, rdx
    rax = t391;

    // 0x14115931b: sub rbx, rdx
    rbx = t392;

    // 0x14115931e: sub rsi, rdx
    rsi = t393;

    // 0x141159321: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7407;

    // 0x141159325: imul rcx, rbx
    rcx = t394;

    // 0x141159329: add rax, rcx
    rax = t395;

    // 0x14115932c: sub rsi, rcx
    rsi = t396;

    // 0x14115932f: sub rbx, rcx
    rbx = t397;

    // 0x141159337: add rax, rsi
    rax = v8880;

    // 0x14115933a: sub rbx, rsi
    rbx = v8896;

    // 0x14115933d: mov r11, qword ptr [rbp - 0x10]
    r11 = v7863;

    // 0x141159341: mov rcx, r11
    rcx = v8924;

    // 0x141159344: mov r9, qword ptr [rbp - 0x48]
    r9 = v8096;

    // 0x141159348: or rcx, r9
    rcx = v8928;

    // 0x14115934f: mov rdx, r14
    rdx = v8735;

    // 0x141159356: or rdx, rcx
    rdx = v8930;

    // 0x141159361: add rbx, rax
    rbx = v8908;

    // 0x141159364: mov rdx, r8
    rdx = v8815;

    // 0x141159367: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2956;

    // 0x14115936e: or rdx, r10
    rdx = v8993;

    // 0x141159371: lea rcx, [r8 + r10]
    rcx = v8993;

    // 0x141159375: mov rax, r8
    rax = v8815;

    // 0x141159378: mov rsi, rcx
    rsi = v9002;

    // 0x14115937e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2893;

    // 0x141159382: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3024;

    // 0x141159389: sub rdi, r12
    rdi = t398;

    // 0x1411593a4: or rdx, r11
    rdx = v9052;

    // 0x1411593a7: or rdx, r14
    rdx = v9059;

    // 0x1411593aa: imul rdi, rdx
    rdi = v9020;

    // 0x1411593ae: add rdi, r12
    rdi = t399;

    // 0x1411593bf: mov r8, r10
    r8 = v8993;

    // 0x1411593cc: mov r11, rax
    r11 = v9004;

    // 0x1411593ec: or r11, rcx
    r11 = v9155;

    // 0x1411593ef: mov rax, qword ptr [rbp - 0x88]
    rax = v2985;

    // 0x1411593f6: sub rax, r11
    rax = v9192;

    // 0x1411593f9: imul rax, rdx
    rax = v9194;

    // 0x1411593fd: add rax, r11
    rax = v9202;

    // 0x141159407: mov eax, dword ptr [rbp - 0x3c]
    rax = t400;

    // 0x14115940a: shr eax, 2
    rax = t401;

    // 0x14115940d: imul ecx, eax, 0x4b9
    rcx = t402;

    // 0x141159413: imul edx, r15d, 0x73e
    rdx = t403;

    // 0x14115941a: add edx, ecx
    rdx = t404;

    // 0x14115941c: imul ecx, dword ptr [rbp - 0x8c], 0x2ce
    rcx = t405;

    // 0x141159426: add ecx, edx
    rcx = t406;

    // 0x141159428: mov eax, dword ptr [rbp - 0x94]
    rax = t243;

    // 0x14115942e: shr eax, 0xb
    rax = t407;

    // 0x141159431: add eax, ecx
    rax = t408;

    // 0x141159433: mov ecx, eax
    rcx = t408;

    // 0x141159435: mov eax, dword ptr [rbp - 0xa0]
    rax = t240;

    // 0x14115943b: shr eax, 0xb
    rax = t409;

    // 0x14115943e: add eax, ecx
    rax = t410;

    // 0x141159440: mov r8d, eax
    r8 = t410;

    // 0x141159443: mov r10d, dword ptr [rbp - 0x90]
    r10 = t251;

    // 0x14115944a: mov ecx, r10d
    rcx = t251;

    // 0x14115944d: shr ecx, 0x14
    rcx = t411;

    // 0x141159452: mov r9d, dword ptr [rbp - 0x98]
    r9 = t250;

    // 0x141159460: seta dl
    rdx = t412;

    // 0x14115946d: mov rax, qword ptr [rbp - 0x148]
    rax = v3804;

    // 0x141159474: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4302;

    // 0x141159482: adc edx, r8d
    rdx = t413;

    // 0x141159485: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6716;

    // 0x141159492: adc cx, 0
    rcx = t414;

    // 0x1411594a0: mov rax, qword ptr [rbp - 0x130]
    rax = v4360;

    // 0x1411594a7: mov r8d, dword ptr [rbp - 0xa8]
    r8 = t249;

    // 0x1411594b2: lea ecx, [rcx + rdx*4]
    rcx = t415;

    // 0x1411594b5: shl ecx, 0x14
    rcx = t416;

    // 0x1411594b8: add ecx, edi
    rcx = t417;

    // 0x1411594ba: add ecx, 0x23c00000
    rcx = t418;

    // 0x1411594ca: imul rdx, rcx
    rdx = t419;

    // 0x1411594d8: imul rsi, rcx
    rsi = t420;

    // 0x1411594dc: mov rax, qword ptr [rbp - 0x60]
    rax = v4403;

    // 0x1411594e0: add rax, rsi
    rax = v9441;

    // 0x1411594e3: imul rax, qword ptr [rbp - 0x50]
    rax = t421;

    // 0x1411594e8: add rdx, rax
    rdx = t422;

    // 0x1411594eb: sub rsi, rax
    rsi = t423;

    // 0x1411594ee: mov rax, qword ptr [rbp - 0x140]
    rax = v4182;

    // 0x1411594f5: add rax, rsi
    rax = t424;

    // 0x1411594f8: imul rax, r13
    rax = v9477;

    // 0x141159506: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2998;

    // 0x141159511: lea r8, [rsi + rcx]
    r8 = v9467;

    // 0x141159515: sub r8, rax
    r8 = t425;

    // 0x141159518: imul r8, qword ptr [rbp - 0x18]
    r8 = t426;

    // 0x14115951d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7863;

    // 0x141159521: or rcx, qword ptr [rbp - 0x30]
    rcx = v7782;

    // 0x141159525: add rdi, rsi
    rdi = v9467;

    // 0x141159528: sub rdi, rax
    rdi = t427;

    // 0x14115952b: sub rdi, r8
    rdi = t428;

    // 0x141159540: add r9, rsi
    r9 = t429;

    // 0x141159543: sub r9, rax
    r9 = t430;

    // 0x141159546: sub r9, r8
    r9 = t431;

    // 0x141159549: sub r9, rdi
    r9 = v9573;

    // 0x141159556: mov r12, qword ptr [rbp - 0x28]
    r12 = v8006;

    // 0x14115955a: mov r14, r12
    r14 = v9591;

    // 0x14115955d: xor r14, r10
    r14 = v9589;

    // 0x141159564: mov rcx, r14
    rcx = v9602;

    // 0x14115956b: mov r15, r14
    r15 = v9602;

    // 0x141159572: shr r15, cl
    r15 = v9617;

    // 0x14115957f: add r11, r9
    r11 = t432;

    // 0x141159593: mov r14, r12
    r14 = v9591;

    // 0x141159596: xor r14, r10
    r14 = v9652;

    // 0x14115959d: mov rcx, r14
    rcx = v9663;

    // 0x1411595a4: mov r9, r14
    r9 = v9663;

    // 0x1411595d3: add r10, rsi
    r10 = t433;

    // 0x1411595d6: add rdx, rax
    rdx = t434;

    // 0x1411595d9: sub r10, rax
    r10 = t435;

    // 0x1411595dc: add rdx, r8
    rdx = t436;

    // 0x1411595df: sub r10, r8
    r10 = t437;

    // 0x1411595e2: add rdx, rdi
    rdx = v9749;

    // 0x1411595e5: sub r10, rdi
    r10 = v9757;

    // 0x1411595e8: mov r13, qword ptr [rbp - 0x48]
    r13 = v8096;

    // 0x1411595f0: add rdx, r11
    rdx = v9765;

    // 0x1411595f3: sub r10, r11
    r10 = v9773;

    // 0x141159600: add rsi, r10
    rsi = t438;

    // 0x141159603: mov r12, qword ptr [rbp - 0x78]
    r12 = v8735;

    // 0x14115960b: add rsi, rdx
    rsi = v9787;

    // 0x14115961c: mov rax, qword ptr [rbp - 0xd8]
    rax = v3024;

    // 0x141159623: sub rdx, rax
    rdx = t439;

    // 0x141159630: add rdi, rdx
    rdi = t440;

    // 0x141159637: add rdi, rax
    rdi = v9836;

    // 0x141159655: sub r8, rdi
    r8 = t441;

    // 0x141159662: add rdx, r8
    rdx = t442;

    // 0x141159669: add rdx, rdi
    rdx = v9860;

    // 0x14115966c: mov rax, qword ptr [rbp - 0x100]
    rax = v7340;

    // 0x141159673: or rax, qword ptr [rbp - 0x110]
    rax = t443;

    // 0x14115967a: mov dil, byte ptr [rbp - 3]
    rdi = t444;

    // 0x14115967e: mov r8b, byte ptr [rbp - 2]
    r8 = t445;

    // 0x141159682: or r8b, dil
    r8 = t445;

    // 0x141159685: or rax, qword ptr [rbp - 0x118]
    rax = t446;

    // 0x14115968c: mov r11, qword ptr [rbp - 0x158]
    r11 = v2673;

    // 0x141159693: mov rax, qword ptr [rbp - 0x20]
    rax = v8737;

    // 0x14115969e: mov rax, qword ptr [rbp - 0x70]
    rax = v9077;

    // 0x1411596a6: mov rax, qword ptr [rbp - 0x88]
    rax = v9206;

    // 0x1411596c2: setne al
    rax = t447;

    // 0x1411596cf: and esi, dword ptr [rbp - 0xac]
    rsi = t448;

    // 0x1411596d5: and esi, dword ptr [rbp - 0xb0]
    rsi = t449;

    // 0x1411596db: or al, dil
    rax = t447;

    // 0x1411596de: movzx r8d, al
    r8 = t450;

    // 0x1411596e2: and r8d, esi
    r8 = t451;

    // 0x1411596e5: mov r15, qword ptr [rbp - 0x10]
    r15 = v7863;

    // 0x1411596e9: or r8d, r15d
    r8 = t451;

    // 0x1411596ec: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3037;

    // 0x1411596f3: imul r8, r10
    r8 = t452;

    // 0x141159701: mov rax, r8
    rax = v10073;

    // 0x141159704: imul rax, rdx
    rax = t453;

    // 0x141159708: add rax, r10
    rax = t454;

    // 0x14115970b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8006;

    // 0x14115970f: mov rsi, rbx
    rsi = v10093;

    // 0x141159729: add r9, rbx
    r9 = v10106;

    // 0x14115972f: mov rdi, rbx
    rdi = v10093;

    // 0x141159759: imul rsi, r8
    rsi = t455;

    // 0x14115975d: sub rsi, r10
    rsi = t456;

    // 0x14115976d: mov rcx, r8
    rcx = v10191;

    // 0x141159773: lea r9, [r8 + rbx]
    r9 = v10191;

    // 0x14115977a: add rdx, rsi
    rdx = t457;

    // 0x141159781: add rax, rdx
    rax = v10085;

    // 0x1411597a3: sub rsi, rdx
    rsi = v10181;

    // 0x1411597a6: add rsi, rcx
    rsi = t458;

    // 0x1411597ad: add rsi, rax
    rsi = v10229;

    // 0x1411597b7: mov r9, qword ptr [rbp - 0x50]
    r9 = v7182;

    // 0x1411597bb: mov rax, r9
    rax = v10319;

    // 0x1411597be: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7223;

    // 0x1411597c5: or rax, r8
    rax = t459;

    // 0x1411597c8: mov r10, qword ptr [rbp - 0x18]
    r10 = v7407;

    // 0x1411597cc: or rax, r10
    rax = t460;

    // 0x1411597cf: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3471;

    // 0x1411597d6: imul rax, rcx
    rax = t461;

    // 0x1411597da: mov rsi, rbx
    rsi = v10093;

    // 0x1411597dd: sub rsi, rax
    rsi = t462;

    // 0x1411597ea: add rsi, rdx
    rsi = t463;

    // 0x1411597ed: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7782;

    // 0x1411597f5: sub rcx, rax
    rcx = t464;

    // 0x1411597f8: sub rcx, rsi
    rcx = v10373;

    // 0x141159800: add rsi, rax
    rsi = v10343;

    // 0x14115980d: add rax, rsi
    rax = t465;

    // 0x141159810: add rax, rcx
    rax = v10403;

    // 0x141159824: add rax, qword ptr [rbp - 0x128]
    rax = t466;

    // 0x14115982b: imul rax, r9
    rax = t467;

    // 0x14115982f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7436;

    // 0x141159836: sub rdx, rax
    rdx = t468;

    // 0x141159843: add rcx, rdx
    rcx = t469;

    // 0x141159846: imul rcx, r10
    rcx = t470;

    // 0x14115984a: add rcx, rax
    rcx = t471;

    // 0x14115984d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7892;

    // 0x141159854: sub rdx, rcx
    rdx = t472;

    // 0x141159861: add rax, rdx
    rax = t473;

    // 0x141159868: add rax, rcx
    rax = v10468;

    // 0x141159875: sub rcx, rax
    rcx = t474;

    // 0x14115987c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2792;

    // 0x141159883: lea rdx, [rcx + rdi]
    rdx = v10522;

    // 0x141159887: add rdx, rax
    rdx = t475;

    // 0x141159894: sub rsi, rdx
    rsi = t476;

    // 0x141159897: add rax, rdi
    rax = t477;

    // 0x14115989a: add rax, rcx
    rax = v10544;

    // 0x1411598a7: add rcx, rax
    rcx = t478;

    // 0x1411598ae: add rcx, rsi
    rcx = v10562;

    // 0x1411598e1: mov rdi, r9
    rdi = v10319;

    // 0x1411598e4: mov rax, r9
    rax = v10319;

    // 0x1411598f1: imul rdi, rcx
    rdi = t479;

    // 0x1411598ff: add rcx, rdi
    rcx = t480;

    // 0x141159902: imul rcx, r8
    rcx = v10647;

    // 0x141159906: sub rdi, rcx
    rdi = t481;

    // 0x141159913: add rdx, rdi
    rdx = t482;

    // 0x141159916: imul rdx, r10
    rdx = t483;

    // 0x14115991a: sub rdi, rdx
    rdi = t484;

    // 0x141159927: add rsi, rdi
    rsi = t485;

    // 0x14115992a: mov r9, rdi
    r9 = v10681;

    // 0x14115993b: imul rax, rdi
    rax = t486;

    // 0x14115993f: sub r9, rsi
    r9 = v10699;

    // 0x141159942: add rdi, r9
    rdi = t487;

    // 0x14115994a: sub r9, rdi
    r9 = v10711;

    // 0x141159957: add r8, r9
    r8 = t488;

    // 0x14115995e: add rax, qword ptr [rbp - 0xe0]
    rax = t489;

    // 0x141159965: add rax, rcx
    rax = t490;

    // 0x141159968: add rax, rdx
    rax = t491;

    // 0x14115996b: add rax, rsi
    rax = v10769;

    // 0x14115996e: add rax, rdi
    rax = v10777;

    // 0x141159971: add rax, r8
    rax = v10785;

    // 0x14115997e: add rcx, rax
    rcx = t492;

    // 0x141159981: add rcx, qword ptr [rbp - 0x20]
    rcx = t493;

    // 0x141159985: mov r12, r11
    r12 = v9940;

    // 0x14115998f: pop rbp
    rbp = v2057;

    // 0x1403c59c8: mov rsp, r12
    rsp = v10819;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8983;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9966;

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
    r9 = v9979;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9819;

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
    rbx = v9905;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10300;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10411;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c59d8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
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
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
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
    *(uint8_t*)0x7fff001fee97 = t508;
    *(uint8_t*)0x7fff001fee96 = t509;
    *(uint8_t*)0x7fff001fee95 = t510;
    *(uint8_t*)0x7fff001fee94 = t511;
    *(uint8_t*)0x7fff001fee93 = t512;
    *(uint8_t*)0x7fff001fee92 = t513;
    *(uint8_t*)0x7fff001fee91 = t514;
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
    *(uint8_t*)0x7fff001feecf = t515;
    *(uint8_t*)0x7fff001feece = t516;
    *(uint8_t*)0x7fff001feecd = t517;
    *(uint8_t*)0x7fff001feecc = t518;
    *(uint8_t*)0x7fff001feecb = t519;
    *(uint8_t*)0x7fff001feeca = t520;
    *(uint8_t*)0x7fff001feec9 = t521;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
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
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t536;
    *(uint8_t*)0x7fff001fef3e = t537;
    *(uint8_t*)0x7fff001fef3d = t538;
    *(uint8_t*)0x7fff001fef3c = t539;
    *(uint8_t*)0x7fff001fef3b = t540;
    *(uint8_t*)0x7fff001fef3a = t541;
    *(uint8_t*)0x7fff001fef39 = t542;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t543;
    *(uint8_t*)0x7fff001fef46 = t544;
    *(uint8_t*)0x7fff001fef45 = t545;
    *(uint8_t*)0x7fff001fef44 = t546;
    *(uint8_t*)0x7fff001fef43 = t547;
    *(uint8_t*)0x7fff001fef42 = t548;
    *(uint8_t*)0x7fff001fef41 = t549;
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
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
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
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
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
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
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

    // 0x14043b915: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f04d3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f04e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141158167: push rbp
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141158176: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x58;
    *(uint8_t*)0x7fff001fed4e = 0x23;
    *(uint8_t*)0x7fff001fed4d = 0x9b;
    *(uint8_t*)0x7fff001fed4c = 0xcc;
    *(uint8_t*)0x7fff001fed4b = 0x99;
    *(uint8_t*)0x7fff001fed4a = 0x96;
    *(uint8_t*)0x7fff001fed49 = 0x4a;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141158182: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t578;
    *(uint8_t*)0x7fff001fedce = t579;
    *(uint8_t*)0x7fff001fedcd = t580;
    *(uint8_t*)0x7fff001fedcc = t581;
    *(uint8_t*)0x7fff001fedcb = t582;
    *(uint8_t*)0x7fff001fedca = t583;
    *(uint8_t*)0x7fff001fedc9 = t584;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1411581a6: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1411581d3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8dfce31f8f12f42e;

    // 0x1411581e2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t585;
    *(uint8_t*)0x7fff001fedc6 = t586;
    *(uint8_t*)0x7fff001fedc5 = t587;
    *(uint8_t*)0x7fff001fedc4 = t588;
    *(uint8_t*)0x7fff001fedc3 = t589;
    *(uint8_t*)0x7fff001fedc2 = t590;
    *(uint8_t*)0x7fff001fedc1 = t591;
    *(uint64_t*)0x7fff001fedc0 = v2893;

    // 0x1411581f2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xccc9f31696019700;

    // 0x141158206: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xccc9f316960196ff;

    // 0x14115821d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v2956;

    // 0x141158251: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t592;
    *(uint8_t*)0x7fff001fedae = t593;
    *(uint8_t*)0x7fff001fedad = t594;
    *(uint8_t*)0x7fff001fedac = t595;
    *(uint8_t*)0x7fff001fedab = t596;
    *(uint8_t*)0x7fff001fedaa = t597;
    *(uint8_t*)0x7fff001feda9 = t598;
    *(uint64_t*)0x7fff001feda8 = v2985;

    // 0x141158260: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2998;

    // 0x14115826f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t599;
    *(uint8_t*)0x7fff001fee06 = t600;
    *(uint8_t*)0x7fff001fee05 = t601;
    *(uint8_t*)0x7fff001fee04 = t602;
    *(uint8_t*)0x7fff001fee03 = t603;
    *(uint8_t*)0x7fff001fee02 = t604;
    *(uint8_t*)0x7fff001fee01 = t605;
    *(uint64_t*)0x7fff001fee00 = v3011;

    // 0x14115827b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t606;
    *(uint8_t*)0x7fff001fed5e = t607;
    *(uint8_t*)0x7fff001fed5d = t608;
    *(uint8_t*)0x7fff001fed5c = t609;
    *(uint8_t*)0x7fff001fed5b = t610;
    *(uint8_t*)0x7fff001fed5a = t611;
    *(uint8_t*)0x7fff001fed59 = t612;
    *(uint64_t*)0x7fff001fed58 = v3024;

    // 0x14115828a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x1411582a7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3054;

    // 0x14115830a: mov dword ptr [r8 + rax], edi
    *(uint32_t*)0x7fff001fecc0 = 0x64a36434;

    // 0x1411583c7: movups xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1411583fb: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t620;
    *(uint8_t*)0x7fff001fecd6 = t621;
    *(uint8_t*)0x7fff001fecd5 = t622;
    *(uint8_t*)0x7fff001fecd4 = t623;
    *(uint8_t*)0x7fff001fecd3 = t624;
    *(uint8_t*)0x7fff001fecd2 = t625;
    *(uint8_t*)0x7fff001fecd1 = t626;
    *(uint64_t*)0x7fff001fecd0 = v3471;

    // 0x141158402: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2925;

    // 0x141158424: cmp rcx, rdi
    *(bytes<0>*)<sym> = t627;

    // 0x141158427: adc edx, 0
    *(bytes<0>*)<sym> = t628;

    // 0x141158437: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x14115843f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3584;

    // 0x14115845a: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x37244c8103fb843;

    // 0x14115845d: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14115846d: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x37244c8103fb844;

    // 0x141158476: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3639;

    // 0x1411584bf: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3720;

    // 0x1411584c7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x1411584f1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xee;
    *(uint8_t*)0x7fff001fecee = 0x13;
    *(uint8_t*)0x7fff001feced = 0x20;
    *(uint8_t*)0x7fff001fecec = 0x7b;
    *(uint8_t*)0x7fff001feceb = 0xd9;
    *(uint8_t*)0x7fff001fecea = 0xf7;
    *(uint8_t*)0x7fff001fece9 = 0x50;
    *(uint64_t*)0x7fff001fece8 = v3804;

    // 0x141158550: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1411585ce: cmp r11, rbx
    *(bytes<0>*)<sym> = v3878;

    // 0x1411585d5: cmp rsi, rbx
    *(bytes<0>*)<sym> = v3909;

    // 0x1411585f2: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411585fb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115860f: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x54;
    *(uint8_t*)0x7fff001fecf6 = 0x11;
    *(uint8_t*)0x7fff001fecf5 = 0x1c;
    *(uint8_t*)0x7fff001fecf4 = 0x65;
    *(uint8_t*)0x7fff001fecf3 = 0x62;
    *(uint8_t*)0x7fff001fecf2 = 0x81;
    *(uint8_t*)0x7fff001fecf1 = 0x6f;
    *(uint64_t*)0x7fff001fecf0 = v4182;

    // 0x14115863b: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x5e;
    *(uint8_t*)0x7fff001fedfe = 0x22;
    *(uint8_t*)0x7fff001fedfd = 0x34;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0xf4;
    *(uint8_t*)0x7fff001fedfa = 0x29;
    *(uint8_t*)0x7fff001fedf9 = 0x48;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x141158674: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x54;
    *(uint8_t*)0x7fff001fecfe = 0x11;
    *(uint8_t*)0x7fff001fecfd = 0x1c;
    *(uint8_t*)0x7fff001fecfc = 0x65;
    *(uint8_t*)0x7fff001fecfb = 0x62;
    *(uint8_t*)0x7fff001fecfa = 0x81;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v4302;

    // 0x1411586a3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x9a;
    *(uint8_t*)0x7fff001fed06 = 0xdb;
    *(uint8_t*)0x7fff001fed05 = 0xde;
    *(uint8_t*)0x7fff001fed04 = 0x4f;
    *(uint8_t*)0x7fff001fed03 = 0x60;
    *(uint8_t*)0x7fff001fed02 = 0xd1;
    *(uint8_t*)0x7fff001fed01 = 0xe;
    *(uint64_t*)0x7fff001fed00 = v4360;

    // 0x1411586cc: lea eax, [rdx + r9]
    *(bytes<0>*)<sym> = t629;

    // 0x1411586e9: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4403;

    // 0x1411586f4: lea ecx, [rdi + r9]
    *(bytes<0>*)<sym> = t630;

    // 0x141158704: mov ebx, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x14115870b: mov r11d, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x14115871a: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t632;
    *(uint8_t*)0x7fff001fedde = t633;
    *(uint8_t*)0x7fff001feddd = t634;
    *(uint8_t*)0x7fff001feddc = t635;
    *(uint8_t*)0x7fff001feddb = t636;
    *(uint8_t*)0x7fff001fedda = t637;
    *(uint8_t*)0x7fff001fedd9 = t638;
    *(uint64_t*)0x7fff001fedd8 = v4425;

    // 0x14115871e: mov ebx, r12d
    *(bytes<0>*)<sym> = t639;

    // 0x141158721: and ebx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x141158724: and edx, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x141158729: and edi, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x141158734: mov r15d, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x14115873b: lea r9d, [r11 - 1]
    *(bytes<0>*)<sym> = t642;

    // 0x141158743: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t643;

    // 0x141158752: cmp r10b, r8b
    *(bytes<0>*)<sym> = t644;

    // 0x141158758: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141158763: cmp r15b, cl
    *(bytes<0>*)<sym> = t645;

    // 0x14115876a: lea r15d, [r11 + 6]
    *(bytes<0>*)<sym> = t646;

    // 0x141158772: cmp r15b, 7
    *(bytes<0>*)<sym> = t647;

    // 0x14115877a: lea r12d, [r14 + r14]
    *(bytes<0>*)<sym> = t648;

    // 0x141158789: cmp r9b, 6
    *(bytes<0>*)<sym> = t649;

    // 0x141158790: cmp cl, r11b
    *(bytes<0>*)<sym> = t650;

    // 0x14115879a: cmp r9b, r15b
    *(bytes<0>*)<sym> = t651;

    // 0x1411587a1: lea r15d, [r10 + r8]
    *(bytes<0>*)<sym> = t652;

    // 0x1411587ac: lea ecx, [r15 + 4]
    *(bytes<0>*)<sym> = t653;

    // 0x1411587b9: mov r12d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1411587cd: test r15b, 7
    *(bytes<0>*)<sym> = t655;

    // 0x1411587d8: cmp r14b, 3
    *(bytes<0>*)<sym> = t656;

    // 0x1411587e9: test r10b, 7
    *(bytes<0>*)<sym> = t657;

    // 0x1411587f4: cmp r12b, r14b
    *(bytes<0>*)<sym> = t658;

    // 0x1411587ff: mov r14d, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x141158802: shr r14d, 0x14
    *(bytes<0>*)<sym> = t660;

    // 0x141158830: and r8d, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x141158833: add r8d, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x14115883b: lea r11d, [rax + rsi]
    *(bytes<0>*)<sym> = t663;

    // 0x141158845: and r11d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x141158848: neg r8d
    *(bytes<0>*)<sym> = t665;

    // 0x14115884b: cmp edx, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x141158854: shr ebx, 0x13
    *(bytes<0>*)<sym> = t667;

    // 0x141158857: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141158859: lea r8d, [rax + r8 + 0xc4f8b]
    *(bytes<0>*)<sym> = t668;

    // 0x141158866: lea edi, [rbx + r10*2]
    *(bytes<0>*)<sym> = t669;

    // 0x141158871: and ebx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x141158873: and r8d, r14d
    *(bytes<0>*)<sym> = t671;

    // 0x141158876: cmp r11d, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x14115887d: cmp r11d, esi
    *(bytes<0>*)<sym> = t673;

    // 0x141158880: mov r11d, r10d
    *(bytes<0>*)<sym> = t674;

    // 0x141158888: sub r11d, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x14115888b: shl r11d, 0x14
    *(bytes<0>*)<sym> = t676;

    // 0x14115888f: add r11d, r8d
    *(bytes<0>*)<sym> = t677;

    // 0x141158892: add r11d, 0x97e00000
    *(bytes<0>*)<sym> = t678;

    // 0x141158899: shr r11d, cl
    *(bytes<0>*)<sym> = t679;

    // 0x14115889c: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t680;

    // 0x1411588a0: and eax, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x1411588a3: add eax, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1411588a8: sub r8d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1411588ae: shr ecx, 0x14
    *(bytes<0>*)<sym> = t684;

    // 0x1411588b1: add ecx, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1411588b7: shr r11d, 0x13
    *(bytes<0>*)<sym> = t686;

    // 0x1411588bb: and r11d, edi
    *(bytes<0>*)<sym> = t687;

    // 0x1411588be: sub ecx, r11d
    *(bytes<0>*)<sym> = t688;

    // 0x1411588c6: and eax, edi
    *(bytes<0>*)<sym> = t689;

    // 0x1411588c8: and ebx, edi
    *(bytes<0>*)<sym> = t690;

    // 0x1411588ca: and r9d, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x1411588cd: add esi, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x1411588d3: and r10d, edi
    *(bytes<0>*)<sym> = t693;

    // 0x1411588d6: add r9d, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1411588d9: and esi, edi
    *(bytes<0>*)<sym> = t695;

    // 0x1411588e1: neg r9d
    *(bytes<0>*)<sym> = t696;

    // 0x1411588e4: cmp ebx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x1411588ea: lea edi, [r8 + r9]
    *(bytes<0>*)<sym> = t698;

    // 0x1411588ee: add edi, 0xc4f8b
    *(bytes<0>*)<sym> = t699;

    // 0x1411588f7: shr eax, 0x13
    *(bytes<0>*)<sym> = t700;

    // 0x1411588fa: cmp ebx, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x141158901: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t702;

    // 0x141158904: and eax, edx
    *(bytes<0>*)<sym> = t703;

    // 0x141158906: and edi, r14d
    *(bytes<0>*)<sym> = t704;

    // 0x141158909: cmp esi, edi
    *(bytes<0>*)<sym> = t705;

    // 0x14115890f: cmp esi, r10d
    *(bytes<0>*)<sym> = t706;

    // 0x141158916: sub ecx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x141158918: add ecx, 0x97e
    *(bytes<0>*)<sym> = t708;

    // 0x141158920: shl ecx, 0x14
    *(bytes<0>*)<sym> = t709;

    // 0x141158923: or ecx, edi
    *(bytes<0>*)<sym> = t710;

    // 0x14115892a: and eax, edx
    *(bytes<0>*)<sym> = t711;

    // 0x14115893a: and edx, esi
    *(bytes<0>*)<sym> = t712;

    // 0x14115893c: shr edx, 0xb
    *(bytes<0>*)<sym> = t713;

    // 0x14115893f: shr eax, 2
    *(bytes<0>*)<sym> = t714;

    // 0x141158942: imul eax, eax, 0x597
    *(bytes<0>*)<sym> = t715;

    // 0x14115894a: shl esi, 0xa
    *(bytes<0>*)<sym> = t716;

    // 0x14115894d: lea esi, [rsi + rdx*4]
    *(bytes<0>*)<sym> = t717;

    // 0x141158950: add esi, eax
    *(bytes<0>*)<sym> = t718;

    // 0x141158957: and ecx, eax
    *(bytes<0>*)<sym> = t719;

    // 0x14115895b: shl eax, 0xa
    *(bytes<0>*)<sym> = t720;

    // 0x14115895e: lea eax, [rax + rcx*4]
    *(bytes<0>*)<sym> = t721;

    // 0x141158963: shr eax, 0xb
    *(bytes<0>*)<sym> = t722;

    // 0x141158966: imul edi, ecx, 0x4b
    *(bytes<0>*)<sym> = t723;

    // 0x141158969: add eax, edi
    *(bytes<0>*)<sym> = t724;

    // 0x14115896b: add eax, esi
    *(bytes<0>*)<sym> = t725;

    // 0x14115896d: imul edi, edx, 0x597
    *(bytes<0>*)<sym> = t726;

    // 0x141158975: shr edi, 0xb
    *(bytes<0>*)<sym> = t727;

    // 0x141158978: add edi, eax
    *(bytes<0>*)<sym> = t728;

    // 0x14115897a: imul ecx, ecx, 0x597
    *(bytes<0>*)<sym> = t729;

    // 0x141158980: shl ebx, 0xb
    *(bytes<0>*)<sym> = t730;

    // 0x141158983: add ebx, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x141158985: shl edx, 0xb
    *(bytes<0>*)<sym> = t732;

    // 0x141158988: add edx, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x141158992: and r9d, eax
    *(bytes<0>*)<sym> = t734;

    // 0x141158998: and r10d, eax
    *(bytes<0>*)<sym> = t735;

    // 0x14115899e: and r11d, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x1411589a7: lea ebx, [rdx + r8]
    *(bytes<0>*)<sym> = t737;

    // 0x1411589ae: and r12d, r14d
    *(bytes<0>*)<sym> = t738;

    // 0x1411589b4: shr eax, 7
    *(bytes<0>*)<sym> = t739;

    // 0x1411589ba: shr r14d, 0x14
    *(bytes<0>*)<sym> = t740;

    // 0x1411589c1: cmp ecx, r9d
    *(bytes<0>*)<sym> = t741;

    // 0x1411589c8: cmp r10d, r9d
    *(bytes<0>*)<sym> = t742;

    // 0x1411589cb: adc r15d, edi
    *(bytes<0>*)<sym> = t743;

    // 0x1411589ce: cmp r12d, r11d
    *(bytes<0>*)<sym> = t744;

    // 0x1411589d6: lea r10d, [r14 + r15*4]
    *(bytes<0>*)<sym> = t745;

    // 0x1411589df: lea r9d, [r10 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x1411589e6: shl r9d, 0xd
    *(bytes<0>*)<sym> = t747;

    // 0x1411589ea: add edx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x1411589ec: or eax, r9d
    *(bytes<0>*)<sym> = t749;

    // 0x1411589ef: and eax, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x1411589f1: add edx, r8d
    *(bytes<0>*)<sym> = t751;

    // 0x1411589f4: add edx, r9d
    *(bytes<0>*)<sym> = t752;

    // 0x1411589f7: add eax, eax
    *(bytes<0>*)<sym> = t753;

    // 0x1411589fb: sub ebx, eax
    *(bytes<0>*)<sym> = t754;

    // 0x141158a00: and r13d, 0x3ff
    *(bytes<0>*)<sym> = t755;

    // 0x141158a07: shl r13d, 9
    *(bytes<0>*)<sym> = t756;

    // 0x141158a0e: shl r14d, 9
    *(bytes<0>*)<sym> = t757;

    // 0x141158a12: and r14d, 0x80000
    *(bytes<0>*)<sym> = t758;

    // 0x141158a1c: and r8d, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x141158a1f: add r8d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x141158a24: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t761;

    // 0x141158a28: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = t762;
    *(uint8_t*)0x7fff001fede2 = t763;
    *(uint8_t*)0x7fff001fede1 = t764;
    *(uint32_t*)0x7fff001fede0 = v5922;

    // 0x141158a2b: add ebx, esi
    *(bytes<0>*)<sym> = t765;

    // 0x141158a30: sub r9d, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x141158a33: and edi, 0xfff
    *(bytes<0>*)<sym> = t767;

    // 0x141158a3b: shr edi, 6
    *(bytes<0>*)<sym> = t768;

    // 0x141158a41: shr r8d, 0x13
    *(bytes<0>*)<sym> = t769;

    // 0x141158a45: lea r8d, [r8 + r10*2]
    *(bytes<0>*)<sym> = t770;

    // 0x141158a49: add r8d, 0x54e
    *(bytes<0>*)<sym> = t771;

    // 0x141158a50: and r8d, edi
    *(bytes<0>*)<sym> = t772;

    // 0x141158a58: and eax, edi
    *(bytes<0>*)<sym> = t773;

    // 0x141158a5d: and r11d, edi
    *(bytes<0>*)<sym> = t774;

    // 0x141158a63: shr edi, 0xd
    *(bytes<0>*)<sym> = t775;

    // 0x141158a66: shr esi, 7
    *(bytes<0>*)<sym> = t776;

    // 0x141158a6f: and edx, r15d
    *(bytes<0>*)<sym> = t777;

    // 0x141158a78: cmp edx, eax
    *(bytes<0>*)<sym> = t778;

    // 0x141158a7f: cmp edx, r12d
    *(bytes<0>*)<sym> = t779;

    // 0x141158a86: sub esi, r8d
    *(bytes<0>*)<sym> = t780;

    // 0x141158a89: and ebx, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x141158a8e: shr edx, 0xb
    *(bytes<0>*)<sym> = t782;

    // 0x141158a91: add ecx, esi
    *(bytes<0>*)<sym> = t783;

    // 0x141158a93: shl ecx, 9
    *(bytes<0>*)<sym> = t784;

    // 0x141158a9a: cmp r8d, r13d
    *(bytes<0>*)<sym> = t785;

    // 0x141158a9d: adc ecx, edx
    *(bytes<0>*)<sym> = t786;

    // 0x141158a9f: shr eax, 0x13
    *(bytes<0>*)<sym> = t787;

    // 0x141158aa2: lea eax, [rax + rsi*2]
    *(bytes<0>*)<sym> = t788;

    // 0x141158aa5: add eax, 0x54e
    *(bytes<0>*)<sym> = t789;

    // 0x141158aaa: shr r14d, 0x13
    *(bytes<0>*)<sym> = t790;

    // 0x141158aae: lea edx, [r14 + rcx*2]
    *(bytes<0>*)<sym> = t791;

    // 0x141158ab2: and edx, eax
    *(bytes<0>*)<sym> = t792;

    // 0x141158ab4: cmp ebx, r11d
    *(bytes<0>*)<sym> = t793;

    // 0x141158abb: cmp ebx, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x141158ac2: add esi, ecx
    *(bytes<0>*)<sym> = t795;

    // 0x141158ac4: sub esi, edx
    *(bytes<0>*)<sym> = t796;

    // 0x141158acb: shl eax, 7
    *(bytes<0>*)<sym> = t797;

    // 0x141158ace: add eax, edi
    *(bytes<0>*)<sym> = t798;

    // 0x141158ad0: add eax, 0x15380
    *(bytes<0>*)<sym> = t799;

    // 0x141158ad7: and ecx, 0x7ffff
    *(bytes<0>*)<sym> = t800;

    // 0x141158add: and eax, r9d
    *(bytes<0>*)<sym> = t801;

    // 0x141158ae0: add ecx, r9d
    *(bytes<0>*)<sym> = t802;

    // 0x141158ae3: add eax, eax
    *(bytes<0>*)<sym> = t803;

    // 0x141158ae7: sub ecx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x141158aee: and edx, eax
    *(bytes<0>*)<sym> = t805;

    // 0x141158af0: cmp edx, r11d
    *(bytes<0>*)<sym> = t806;

    // 0x141158af9: and ecx, eax
    *(bytes<0>*)<sym> = t807;

    // 0x141158afb: cmp edx, ecx
    *(bytes<0>*)<sym> = t808;

    // 0x141158b02: and dword ptr [rbp - 0x3c], r15d
    *(uint8_t*)0x7fff001fedf7 = t809;
    *(uint8_t*)0x7fff001fedf6 = t810;
    *(uint8_t*)0x7fff001fedf5 = t811;
    *(uint8_t*)0x7fff001fedf4 = t812;
    *(uint32_t*)0x7fff001fedf4 = t813;

    // 0x141158b06: shl r15d, 0x14
    *(bytes<0>*)<sym> = t814;

    // 0x141158b0a: or r15d, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x141158b3b: and ebx, r15d
    *(bytes<0>*)<sym> = t816;

    // 0x141158b43: and r15d, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x141158ba5: imul eax, r15d, 0x2ce
    *(bytes<0>*)<sym> = t818;

    // 0x141158bac: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t819;
    *(uint8_t*)0x7fff001fed92 = t820;
    *(uint8_t*)0x7fff001fed91 = t821;
    *(uint8_t*)0x7fff001fed90 = t822;
    *(uint32_t*)0x7fff001fed90 = v6564;

    // 0x141158bb2: shl eax, 0xb
    *(bytes<0>*)<sym> = t823;

    // 0x141158bb7: shr ecx, 0xb
    *(bytes<0>*)<sym> = t824;

    // 0x141158bba: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = t825;
    *(uint8_t*)0x7fff001feda6 = t826;
    *(uint8_t*)0x7fff001feda5 = t827;
    *(uint8_t*)0x7fff001feda4 = t828;
    *(uint32_t*)0x7fff001feda4 = v6586;

    // 0x141158bc0: imul edi, ecx, 0x4b9
    *(bytes<0>*)<sym> = t829;

    // 0x141158bc6: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = t830;
    *(uint8_t*)0x7fff001fed9e = t831;
    *(uint8_t*)0x7fff001fed9d = t832;
    *(uint8_t*)0x7fff001fed9c = t833;
    *(uint32_t*)0x7fff001fed9c = v6601;

    // 0x141158bce: shl ecx, 0xb
    *(bytes<0>*)<sym> = t834;

    // 0x141158bd1: imul edi, r15d, 0x4b9
    *(bytes<0>*)<sym> = t835;

    // 0x141158bd8: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = t836;
    *(uint8_t*)0x7fff001fed96 = t837;
    *(uint8_t*)0x7fff001fed95 = t838;
    *(uint8_t*)0x7fff001fed94 = t839;
    *(uint32_t*)0x7fff001fed94 = v6623;

    // 0x141158bde: add ecx, edi
    *(bytes<0>*)<sym> = t840;

    // 0x141158be0: lea ebx, [rcx + rax]
    *(bytes<0>*)<sym> = t841;

    // 0x141158be3: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t842;

    // 0x141158be6: add edi, 0xbb77f
    *(bytes<0>*)<sym> = t843;

    // 0x141158bec: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = t844;
    *(uint8_t*)0x7fff001fed8a = t845;
    *(uint8_t*)0x7fff001fed89 = t846;
    *(uint8_t*)0x7fff001fed88 = t847;
    *(uint32_t*)0x7fff001fed88 = v6650;

    // 0x141158bf7: and ecx, eax
    *(bytes<0>*)<sym> = t848;

    // 0x141158bf9: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t849;
    *(uint8_t*)0x7fff001fed9a = t850;
    *(uint8_t*)0x7fff001fed99 = t851;
    *(uint8_t*)0x7fff001fed98 = t852;
    *(uint32_t*)0x7fff001fed98 = v6668;

    // 0x141158bff: and eax, ebx
    *(bytes<0>*)<sym> = t853;

    // 0x141158c01: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t854;
    *(uint8_t*)0x7fff001feda2 = t855;
    *(uint8_t*)0x7fff001feda1 = t856;
    *(uint8_t*)0x7fff001feda0 = t857;
    *(uint32_t*)0x7fff001feda0 = v6683;

    // 0x141158c0c: and ebx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x141158c0e: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = t859;
    *(uint8_t*)0x7fff001fed8e = t860;
    *(uint8_t*)0x7fff001fed8d = t861;
    *(uint8_t*)0x7fff001fed8c = t862;
    *(uint32_t*)0x7fff001fed8c = v6700;

    // 0x141158c14: and eax, edi
    *(bytes<0>*)<sym> = t863;

    // 0x141158c16: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t864;
    *(uint8_t*)0x7fff001fed2e = t865;
    *(uint8_t*)0x7fff001fed2d = t866;
    *(uint8_t*)0x7fff001fed2c = t867;
    *(uint8_t*)0x7fff001fed2b = t868;
    *(uint8_t*)0x7fff001fed2a = t869;
    *(uint8_t*)0x7fff001fed29 = t870;
    *(uint64_t*)0x7fff001fed28 = v6716;

    // 0x141158c20: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t871;
    *(uint8_t*)0x7fff001fed0e = t872;
    *(uint8_t*)0x7fff001fed0d = t873;
    *(uint8_t*)0x7fff001fed0c = t874;
    *(uint8_t*)0x7fff001fed0b = t875;
    *(uint8_t*)0x7fff001fed0a = t876;
    *(uint8_t*)0x7fff001fed09 = t877;
    *(uint64_t*)0x7fff001fed08 = v6734;

    // 0x141158c43: cmp rsi, rcx
    *(bytes<0>*)<sym> = t878;

    // 0x141158c83: cmp r9, rcx
    *(bytes<0>*)<sym> = t879;

    // 0x141158c8e: and ecx, edi
    *(bytes<0>*)<sym> = t880;

    // 0x141158c92: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t881;
    *(uint8_t*)0x7fff001fed82 = t882;
    *(uint8_t*)0x7fff001fed81 = t883;
    *(uint8_t*)0x7fff001fed80 = t884;
    *(uint32_t*)0x7fff001fed80 = v6860;

    // 0x141158cd3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t885;

    // 0x141158cd9: mov r11d, edx
    *(bytes<0>*)<sym> = t886;

    // 0x141158cdc: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t887;
    *(uint32_t*)0x7fff001fed84 = t886;

    // 0x141158d7c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t888;
    *(uint8_t*)0x7fff001fed1e = t889;
    *(uint8_t*)0x7fff001fed1d = t890;
    *(uint8_t*)0x7fff001fed1c = t891;
    *(uint8_t*)0x7fff001fed1b = t892;
    *(uint8_t*)0x7fff001fed1a = t893;
    *(uint8_t*)0x7fff001fed19 = t894;
    *(uint64_t*)0x7fff001fed18 = v7119;

    // 0x141158d9d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t895;
    *(uint8_t*)0x7fff001fed26 = t896;
    *(uint8_t*)0x7fff001fed25 = t897;
    *(uint8_t*)0x7fff001fed24 = t898;
    *(uint8_t*)0x7fff001fed23 = t899;
    *(uint8_t*)0x7fff001fed22 = t900;
    *(uint8_t*)0x7fff001fed21 = t901;
    *(uint64_t*)0x7fff001fed20 = v7159;

    // 0x141158da6: and ecx, r11d
    *(bytes<0>*)<sym> = t902;

    // 0x141158da9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t903;
    *(uint8_t*)0x7fff001fede6 = t904;
    *(uint8_t*)0x7fff001fede5 = t905;
    *(uint8_t*)0x7fff001fede4 = t906;
    *(uint8_t*)0x7fff001fede3 = t907;
    *(uint8_t*)0x7fff001fede2 = t908;
    *(uint8_t*)0x7fff001fede1 = t909;
    *(uint64_t*)0x7fff001fede0 = v7182;

    // 0x141158dba: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x70;

    // 0x141158dc6: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7223;

    // 0x141158e28: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t910;
    *(uint8_t*)0x7fff001fed36 = t911;
    *(uint8_t*)0x7fff001fed35 = t912;
    *(uint8_t*)0x7fff001fed34 = t913;
    *(uint8_t*)0x7fff001fed33 = t914;
    *(uint8_t*)0x7fff001fed32 = t915;
    *(uint8_t*)0x7fff001fed31 = t916;
    *(uint64_t*)0x7fff001fed30 = v7340;

    // 0x141158e5a: movzx ecx, r10b
    *(bytes<0>*)<sym> = t917;
    *(bytes<0>*)<sym> = t918;

    // 0x141158e5e: and r9d, ecx
    *(bytes<0>*)<sym> = t919;

    // 0x141158e61: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t920;
    *(uint8_t*)0x7fff001fee1e = t921;
    *(uint8_t*)0x7fff001fee1d = t922;
    *(uint8_t*)0x7fff001fee1c = t923;
    *(uint8_t*)0x7fff001fee1b = t924;
    *(uint8_t*)0x7fff001fee1a = t925;
    *(uint8_t*)0x7fff001fee19 = t926;
    *(uint64_t*)0x7fff001fee18 = v7407;

    // 0x141158e6f: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t927;
    *(uint8_t*)0x7fff001fed16 = t928;
    *(uint8_t*)0x7fff001fed15 = t929;
    *(uint8_t*)0x7fff001fed14 = t930;
    *(uint8_t*)0x7fff001fed13 = t931;
    *(uint8_t*)0x7fff001fed12 = t932;
    *(uint8_t*)0x7fff001fed11 = t933;
    *(uint64_t*)0x7fff001fed10 = v7436;

    // 0x141158f9d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7782;

    // 0x141158fe6: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7863;

    // 0x141158ff4: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t934;
    *(uint8_t*)0x7fff001fed3e = t935;
    *(uint8_t*)0x7fff001fed3d = t936;
    *(uint8_t*)0x7fff001fed3c = t937;
    *(uint8_t*)0x7fff001fed3b = t938;
    *(uint8_t*)0x7fff001fed3a = t939;
    *(uint8_t*)0x7fff001fed39 = t940;
    *(uint64_t*)0x7fff001fed38 = v7892;

    // 0x141159007: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7799;

    // 0x14115909f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8096;

    // 0x1411590b4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1c609d073eee66e9;

    // 0x1411590cb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8006;

    // 0x1411590fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbedb058b2e1a2f22;

    // 0x14115913a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7ec326177c649e85;

    // 0x14115926b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xef;
    *(uint8_t*)0x7fff001fedb6 = 0x32;
    *(uint8_t*)0x7fff001fedb5 = 0x3;
    *(uint8_t*)0x7fff001fedb4 = 0x5e;
    *(uint8_t*)0x7fff001fedb3 = 0x10;
    *(uint8_t*)0x7fff001fedb2 = 0xb2;
    *(uint8_t*)0x7fff001fedb1 = 0x26;
    *(uint64_t*)0x7fff001fedb0 = v8643;

    // 0x1411592b0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t941;
    *(uint8_t*)0x7fff001fee16 = t942;
    *(uint8_t*)0x7fff001fee15 = t943;
    *(uint8_t*)0x7fff001fee14 = t944;
    *(uint8_t*)0x7fff001fee13 = t945;
    *(uint8_t*)0x7fff001fee12 = t946;
    *(uint8_t*)0x7fff001fee11 = t947;
    *(uint64_t*)0x7fff001fee10 = v8737;

    // 0x14115934b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8930;

    // 0x141159352: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8735;

    // 0x141159359: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8961;

    // 0x141159394: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x71;

    // 0x1411593b1: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t948;
    *(uint8_t*)0x7fff001fedc6 = t949;
    *(uint8_t*)0x7fff001fedc5 = t950;
    *(uint8_t*)0x7fff001fedc4 = t951;
    *(uint8_t*)0x7fff001fedc3 = t952;
    *(uint8_t*)0x7fff001fedc2 = t953;
    *(uint8_t*)0x7fff001fedc1 = t954;
    *(uint64_t*)0x7fff001fedc0 = v9077;

    // 0x1411593d9: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411593e2: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9107;

    // 0x141159400: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t955;
    *(uint8_t*)0x7fff001fedae = t956;
    *(uint8_t*)0x7fff001fedad = t957;
    *(uint8_t*)0x7fff001fedac = t958;
    *(uint8_t*)0x7fff001fedab = t959;
    *(uint8_t*)0x7fff001fedaa = t960;
    *(uint8_t*)0x7fff001feda9 = t961;
    *(uint64_t*)0x7fff001feda8 = v9206;

    // 0x141159407: mov eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t813;

    // 0x14115940a: shr eax, 2
    *(bytes<0>*)<sym> = t962;

    // 0x14115940d: imul ecx, eax, 0x4b9
    *(bytes<0>*)<sym> = t963;

    // 0x141159413: imul edx, r15d, 0x73e
    *(bytes<0>*)<sym> = t964;

    // 0x14115941a: add edx, ecx
    *(bytes<0>*)<sym> = t965;

    // 0x14115941c: imul ecx, dword ptr [rbp - 0x8c], 0x2ce
    *(bytes<0>*)<sym> = t966;

    // 0x141159426: add ecx, edx
    *(bytes<0>*)<sym> = t967;

    // 0x14115942e: shr eax, 0xb
    *(bytes<0>*)<sym> = t968;

    // 0x141159431: add eax, ecx
    *(bytes<0>*)<sym> = t969;

    // 0x14115943b: shr eax, 0xb
    *(bytes<0>*)<sym> = t970;

    // 0x14115943e: add eax, ecx
    *(bytes<0>*)<sym> = t971;

    // 0x14115944d: shr ecx, 0x14
    *(bytes<0>*)<sym> = t972;

    // 0x141159459: cmp dword ptr [rbp - 0x9c], r9d
    *(bytes<0>*)<sym> = t973;

    // 0x14115947b: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v9346;

    // 0x14115947f: cmp r10d, r9d
    *(bytes<0>*)<sym> = t974;

    // 0x141159482: adc edx, r8d
    *(bytes<0>*)<sym> = t975;

    // 0x14115948c: cmp edi, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t976;

    // 0x1411594b2: lea ecx, [rcx + rdx*4]
    *(bytes<0>*)<sym> = t977;

    // 0x1411594b5: shl ecx, 0x14
    *(bytes<0>*)<sym> = t978;

    // 0x1411594b8: add ecx, edi
    *(bytes<0>*)<sym> = t979;

    // 0x1411594ba: add ecx, 0x23c00000
    *(bytes<0>*)<sym> = t980;

    // 0x141159697: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t981;
    *(uint8_t*)0x7fff001fee46 = t982;
    *(uint8_t*)0x7fff001fee45 = t983;
    *(uint8_t*)0x7fff001fee44 = t984;
    *(uint8_t*)0x7fff001fee43 = t985;
    *(uint8_t*)0x7fff001fee42 = t986;
    *(uint8_t*)0x7fff001fee41 = t987;
    *(uint64_t*)0x7fff001fee40 = v9942;

    // 0x14115969a: mov qword ptr [r11 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t988;
    *(uint8_t*)0x7fff001fee4e = t989;
    *(uint8_t*)0x7fff001fee4d = t990;
    *(uint8_t*)0x7fff001fee4c = t991;
    *(uint8_t*)0x7fff001fee4b = t992;
    *(uint8_t*)0x7fff001fee4a = t993;
    *(uint8_t*)0x7fff001fee49 = t994;
    *(uint64_t*)0x7fff001fee48 = v8983;

    // 0x1411596a2: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t995;
    *(uint8_t*)0x7fff001fee76 = t996;
    *(uint8_t*)0x7fff001fee75 = t997;
    *(uint8_t*)0x7fff001fee74 = t998;
    *(uint8_t*)0x7fff001fee73 = t999;
    *(uint8_t*)0x7fff001fee72 = t1000;
    *(uint8_t*)0x7fff001fee71 = t1001;
    *(uint64_t*)0x7fff001fee70 = v9966;

    // 0x1411596ad: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1002;
    *(uint8_t*)0x7fff001fef2e = t1003;
    *(uint8_t*)0x7fff001fef2d = t1004;
    *(uint8_t*)0x7fff001fef2c = t1005;
    *(uint8_t*)0x7fff001fef2b = t1006;
    *(uint8_t*)0x7fff001fef2a = t1007;
    *(uint8_t*)0x7fff001fef29 = t1008;
    *(uint64_t*)0x7fff001fef28 = v9979;

    // 0x1411596b4: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1009;
    *(uint8_t*)0x7fff001fef36 = t1010;
    *(uint8_t*)0x7fff001fef35 = t1011;
    *(uint8_t*)0x7fff001fef34 = t1012;
    *(uint8_t*)0x7fff001fef33 = t1013;
    *(uint8_t*)0x7fff001fef32 = t1014;
    *(uint8_t*)0x7fff001fef31 = t1015;
    *(uint64_t*)0x7fff001fef30 = v9819;

    // 0x1411596bb: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1016;
    *(uint8_t*)0x7fff001fef96 = t1017;
    *(uint8_t*)0x7fff001fef95 = t1018;
    *(uint8_t*)0x7fff001fef94 = t1019;
    *(uint8_t*)0x7fff001fef93 = t1020;
    *(uint8_t*)0x7fff001fef92 = t1021;
    *(uint8_t*)0x7fff001fef91 = t1022;
    *(uint64_t*)0x7fff001fef90 = v9905;

    // 0x1411596cf: and esi, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t1023;

    // 0x1411596d5: and esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1024;

    // 0x1411596de: movzx r8d, al
    *(bytes<0>*)<sym> = t1025;
    *(bytes<0>*)<sym> = t1026;

    // 0x1411596e2: and r8d, esi
    *(bytes<0>*)<sym> = t1027;

    // 0x141159736: cmp r9, rsi
    *(bytes<0>*)<sym> = v10116;

    // 0x141159788: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411597b0: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t1028;
    *(uint8_t*)0x7fff001fef9e = t1029;
    *(uint8_t*)0x7fff001fef9d = t1030;
    *(uint8_t*)0x7fff001fef9c = t1031;
    *(uint8_t*)0x7fff001fef9b = t1032;
    *(uint8_t*)0x7fff001fef9a = t1033;
    *(uint8_t*)0x7fff001fef99 = t1034;
    *(uint64_t*)0x7fff001fef98 = v10300;

    // 0x141159813: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1035;
    *(uint8_t*)0x7fff001fefb6 = t1036;
    *(uint8_t*)0x7fff001fefb5 = t1037;
    *(uint8_t*)0x7fff001fefb4 = t1038;
    *(uint8_t*)0x7fff001fefb3 = t1039;
    *(uint8_t*)0x7fff001fefb2 = t1040;
    *(uint8_t*)0x7fff001fefb1 = t1041;
    *(uint64_t*)0x7fff001fefb0 = v10411;

    // 0x1411598b1: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1042;
    *(uint8_t*)0x7fff001fefde = t1043;
    *(uint8_t*)0x7fff001fefdd = t1044;
    *(uint8_t*)0x7fff001fefdc = t1045;
    *(uint8_t*)0x7fff001fefdb = t1046;
    *(uint8_t*)0x7fff001fefda = t1047;
    *(uint8_t*)0x7fff001fefd9 = t1048;
    *(uint64_t*)0x7fff001fefd8 = v10574;

    // 0x1411598c2: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4d;
    *(uint8_t*)0x7fff001fefe6 = 0x7f;
    *(uint8_t*)0x7fff001fefe5 = 0x47;
    *(uint8_t*)0x7fff001fefe4 = 0x9e;
    *(uint8_t*)0x7fff001fefe3 = 0x98;
    *(uint8_t*)0x7fff001fefe2 = 0xa4;
    *(uint8_t*)0x7fff001fefe1 = 0xb3;
    *(uint64_t*)0x7fff001fefe0 = v10593;

    // 0x1411598da: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x6c;
    *(uint8_t*)0x7fff001fefee = 0xce;
    *(uint8_t*)0x7fff001fefed = 0x23;
    *(uint8_t*)0x7fff001fefec = 0x27;
    *(uint8_t*)0x7fff001fefeb = 0x3d;
    *(uint8_t*)0x7fff001fefea = 0x78;
    *(uint8_t*)0x7fff001fefe9 = 0xc7;
    *(uint64_t*)0x7fff001fefe8 = v10616;

    // 0x1403c59cb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1403c59d0;

    // 0x1403c59d8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1403c59dc;

    // 0x54111c6562816fbd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1049;
    *(uint8_t*)0x54111c6562816fbd = t1049;

    // 0x54111c6562816fbf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1050;
    *(uint8_t*)0x54111c6562816fbd = t1050;

    // 0x54111c6562816fc1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1051;
    *(uint8_t*)0x54111c6562816fbd = t1051;

    // 0x54111c6562816fc3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1052;
    *(uint8_t*)0x54111c6562816fbd = t1052;

    // 0x54111c6562816fc5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1053;
    *(uint8_t*)0x54111c6562816fbd = t1053;

    // 0x54111c6562816fc7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1054;
    *(uint8_t*)0x54111c6562816fbd = t1054;

    // 0x54111c6562816fc9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1055;
    *(uint8_t*)0x54111c6562816fbd = t1055;

    // 0x54111c6562816fcb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1056;
    *(uint8_t*)0x54111c6562816fbd = t1056;

    // 0x54111c6562816fcd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1057;
    *(uint8_t*)0x54111c6562816fbd = t1057;

    // 0x54111c6562816fcf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1058;
    *(uint8_t*)0x54111c6562816fbd = t1058;

    // 0x54111c6562816fd1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1059;
    *(uint8_t*)0x54111c6562816fbd = t1059;

    // 0x54111c6562816fd3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1060;
    *(uint8_t*)0x54111c6562816fbd = t1060;

    // 0x54111c6562816fd5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1061;
    *(uint8_t*)0x54111c6562816fbd = t1061;

    // 0x54111c6562816fd7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1062;
    *(uint8_t*)0x54111c6562816fbd = t1062;

    // 0x54111c6562816fd9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1063;
    *(uint8_t*)0x54111c6562816fbd = t1063;

    // 0x54111c6562816fdb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1064;
    *(uint8_t*)0x54111c6562816fbd = t1064;

    // 0x54111c6562816fdd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1065;
    *(uint8_t*)0x54111c6562816fbd = t1065;

    // 0x54111c6562816fdf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1066;
    *(uint8_t*)0x54111c6562816fbd = t1066;

    // 0x54111c6562816fe1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1067;
    *(uint8_t*)0x54111c6562816fbd = t1067;

    // 0x54111c6562816fe3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1068;
    *(uint8_t*)0x54111c6562816fbd = t1068;

    // 0x54111c6562816fe5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1069;
    *(uint8_t*)0x54111c6562816fbd = t1069;

    // 0x54111c6562816fe7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1070;
    *(uint8_t*)0x54111c6562816fbd = t1070;

    // 0x54111c6562816fe9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1071;
    *(uint8_t*)0x54111c6562816fbd = t1071;

    // 0x54111c6562816feb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1072;
    *(uint8_t*)0x54111c6562816fbd = t1072;

    // 0x54111c6562816fed: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1073;
    *(uint8_t*)0x54111c6562816fbd = t1073;

    // 0x54111c6562816fef: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1074;
    *(uint8_t*)0x54111c6562816fbd = t1074;

    // 0x54111c6562816ff1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1075;
    *(uint8_t*)0x54111c6562816fbd = t1075;

    // 0x54111c6562816ff3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1076;
    *(uint8_t*)0x54111c6562816fbd = t1076;

    // 0x54111c6562816ff5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1077;
    *(uint8_t*)0x54111c6562816fbd = t1077;

    // 0x54111c6562816ff7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1078;
    *(uint8_t*)0x54111c6562816fbd = t1078;

    // 0x54111c6562816ff9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1079;
    *(uint8_t*)0x54111c6562816fbd = t1079;

    // 0x54111c6562816ffb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1080;
    *(uint8_t*)0x54111c6562816fbd = t1080;

    // 0x54111c6562816ffd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1081;
    *(uint8_t*)0x54111c6562816fbd = t1081;

    // 0x54111c6562816fff: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1082;
    *(uint8_t*)0x54111c6562816fbd = t1082;

    // 0x54111c6562817001: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1083;
    *(uint8_t*)0x54111c6562816fbd = t1083;

    // 0x54111c6562817003: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1084;
    *(uint8_t*)0x54111c6562816fbd = t1084;

    // 0x54111c6562817005: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1085;
    *(uint8_t*)0x54111c6562816fbd = t1085;

    // 0x54111c6562817007: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1086;
    *(uint8_t*)0x54111c6562816fbd = t1086;

    // 0x54111c6562817009: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1087;
    *(uint8_t*)0x54111c6562816fbd = t1087;

    // 0x54111c656281700b: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1088;
    *(uint8_t*)0x54111c6562816fbd = t1088;

    // 0x54111c656281700d: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t1089;
    *(uint8_t*)0x54111c6562816fbd = t1089;
```
