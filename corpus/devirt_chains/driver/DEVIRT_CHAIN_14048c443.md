# Devirtualized pseudocode — chain driver_14048c443

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c443` |
| seed | `0x8d291a5252ae7101` |
| insns_emulated | `4000` |
| expected_insns | `1447` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd0588c834c396f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1367 |
| raw mem_writes | 6463 |
| stmts after lifting | 2980 |
| constant-only writes before fold | 1779 |
| constant-only writes after fold  | 1779 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1023 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9a6eff7862b588ab
   rdx = 0xcd0588c834c383b2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xcd0588c834c396f4
```

## CSE common sub-expressions

```
    t1 = (v2805 * v2792)
    t2 = (v2822 * v2792)
    t3 = (v2824 + v2782)
    t4 = (v2828 + 0xfffffffffffffee0)
    t5 = (v2830 - v2815)
    t6 = (v2846 + v2838)
    t7 = (v3004 + v2807)
    t8 = zext<?>(v3963)
    t9 = zext<?>(v4001)
   t10 = zext<?>(v4013)
   t11 = zext<?>(v4030)
   t12 = zext<?>(v4039)
   t13 = (v3948 >> 0x3a)
   t14 = (v3950 >> 0x1d)
   t15 = zext<?>(v4127)
   t16 = concat(0x0, (((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v4168)
   t18 = zext<?>(v4187)
   t19 = zext<?>(v4198)
   t20 = concat(0x0, (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0))
   t21 = concat(extract<63:8>(v4169), ((v4238 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, (((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, ((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)))
   t25 = zext<?>(v4264)
   t26 = zext<?>(v4273)
   t27 = zext<?>(v4291)
   t28 = zext<?>(v4300)
   t29 = concat(extract<63:8>(v4075), 0x0)
   t30 = concat(0x0, (((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1))
   t31 = zext<?>(v4349)
   t32 = concat(extract<63:8>(v4350), ((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)))
   t33 = (v4362 >> 0x3a)
   t34 = concat(extract<63:8>(v4350), (((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20))
   t35 = concat(extract<63:8>(v4350), ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5))
   t36 = (v4393 >> 0x1d)
   t37 = concat(0x0, (((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4423)
   t39 = zext<?>(v4440)
   t40 = concat(extract<63:8>(v4301), (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0))
   t41 = concat(extract<63:8>(v4424), ((v4463 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)))
   t45 = (v4188 << 0x1d)
   t46 = (v4128 | v4489)
   t47 = (v4503 & v4496)
   t48 = zext<?>(v4513)
   t49 = (v4514 << 0x3a)
   t50 = (v4505 | v4516)
   t51 = (v4532 ^ v4530)
   t52 = (v4534 * v4530)
   t53 = (v4545 >> 0x3c)
   t54 = (v4554 >> 0x20)
   t55 = (v4556 >> (zext<64>(extract<7:0>(v4547)) & 0x3f))
   t56 = (v4563 ^ v4541)
   t57 = (v4579 ^ v4577)
   t58 = (v4581 * v4577)
   t59 = (v4592 >> 0x3c)
   t60 = (v4601 >> 0x20)
   t61 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t62 = (v4570 * v4530)
   t63 = (v4610 ^ v4588)
   t64 = (v4621 * v4577)
   t65 = (v4617 ^ v4628)
   t66 = (v4641 ^ v4639)
   t67 = (v4643 * v4639)
   t68 = (v4654 >> 0x3c)
   t69 = (v4663 >> 0x20)
   t70 = (v4665 >> (zext<64>(extract<7:0>(v4656)) & 0x3f))
   t71 = (v4679 ^ v4632)
   t72 = (v4672 ^ v4650)
   t73 = (v4688 * v4639)
   t74 = (v4695 ^ v4628)
   t75 = (v4706 ^ v4699)
   t76 = (v4708 | v4681)
   t77 = (v4523 ^ v4722)
   t78 = (v4724 * v4722)
   t79 = (v4735 >> 0x3c)
   t80 = (v4744 >> 0x20)
   t81 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t82 = (v4753 ^ v4731)
   t83 = (v4760 * v4722)
   t84 = (v4767 ^ v4628)
   t85 = (v4778 ^ v4771)
   t86 = concat(0x0, (((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20))
   t87 = concat(0x0, ((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5))
   t88 = zext<?>(v4801)
   t89 = concat(extract<63:8>(v4802), (((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5) & ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)))
   t90 = concat(extract<63:8>(v4802), ((((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5) & ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)) ^ ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)))
   t91 = (v4780 | v4715)
   t92 = concat(extract<63:8>(v4802), ~(((((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5) & ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)) ^ ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5))))
   t93 = concat(extract<63:8>(v4818), ((v4823 == 0) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v4818), (((v4823 == 0) ? 0x1 : 0x0) & ~(((((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5) & ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)) ^ ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)))))
   t95 = concat(0x0, (((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5) & (((v4823 == 0) ? 0x1 : 0x0) & ~(((((((((((~(v4415) & ~(v4419)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4371)) & 0x20) >> 0x5) & ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5)) ^ ((((((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1) + zext<?>(v4343)) & 0x20) >> 0x5))))))
   t96 = zext<?>(v4851)
   t97 = zext<?>(v4856)
   t98 = zext<?>(v4863)
   t99 = zext<?>(v4872)
  t100 = zext<?>(v4892)
  t101 = zext<?>(v4895)
  t102 = zext<?>(v4953)
  t103 = zext<?>(v4960)
  t104 = zext<?>(v4968)
  t105 = zext<?>(v4977)
  t106 = zext<?>(v4984)
  t107 = zext<?>(v4987)
  t108 = zext<?>(v4998)
  t109 = zext<?>(v5006)
  t110 = concat(0x0, (((~(v5033) & ~(v5037)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5041)
  t112 = zext<?>(v5050)
  t113 = zext<?>(v5058)
  t114 = zext<?>(v5067)
  t115 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v5077, v5078)
  t116 = (v5365 - v5363)
  t117 = (v6621 ^ v6617)
  t118 = (v6623 * v6617)
  t119 = (v6634 >> 0x3c)
  t120 = (v6643 >> 0x20)
  t121 = (v6645 >> (zext<64>(extract<7:0>(v6636)) & 0x3f))
  t122 = (v6652 ^ v6630)
  t123 = (v6668 ^ v6666)
  t124 = (v6670 * v6666)
  t125 = (v6681 >> 0x3c)
  t126 = (v6690 >> 0x20)
  t127 = (v6692 >> (zext<64>(extract<7:0>(v6683)) & 0x3f))
  t128 = (v6659 * v6617)
  t129 = (v6699 ^ v6677)
  t130 = (v6710 * v6666)
  t131 = (v6706 ^ v6717)
  t132 = (v6730 ^ v6728)
  t133 = (v6732 * v6728)
  t134 = (v6743 >> 0x3c)
  t135 = (v6752 >> 0x20)
  t136 = (v6754 >> (zext<64>(extract<7:0>(v6745)) & 0x3f))
  t137 = (v6768 + v6721)
  t138 = (v6761 ^ v6739)
  t139 = (v6778 * v6728)
  t140 = (v6785 ^ v6717)
  t141 = (v6796 ^ v6789)
  t142 = (v6807 ^ v6805)
  t143 = (v6811 * v6805)
  t144 = (v6822 >> 0x3c)
  t145 = (v6831 >> 0x20)
  t146 = (v6833 >> (zext<64>(extract<7:0>(v6824)) & 0x3f))
  t147 = (v6840 ^ v6818)
  t148 = (v6847 * v6805)
  t149 = (v6854 ^ v6717)
  t150 = (v6865 ^ v6858)
  t151 = (v6867 | v6798)
  t152 = concat(0x0, ((v6978 == 1) ? 0x1 : 0x0))
  t153 = (v6984 ^ v6982)
  t154 = (v6986 * v6982)
  t155 = (v6997 >> 0x3c)
  t156 = (v7006 >> 0x20)
  t157 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
  t158 = (v7015 ^ v6993)
  t159 = (v7022 * v6982)
  t160 = (v7029 ^ v6717)
  t161 = concat(0x0, ((v7048 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7054)
  t163 = (v6770 * v7055)
  t164 = (v7203 - v7177)
  t165 = (v7555 - v7547)
  t166 = (v7607 + v7557)
  t167 = (v7658 - v7650)
  t168 = (v7668 + v7660)
  t169 = (v7830 - v7817)
  t170 = (v8175 - v7650)
  t171 = (v8239 + v8193)
  t172 = (v8278 - v7650)
  t173 = (v8325 + v8317)
  t174 = (v8335 + v3101)
  t175 = (v8353 + v8376)
  t176 = (v8378 + v8386)
  t177 = (v8417 - v8419)
  t178 = (v8429 * v8421)
  t179 = (v8419 + v8431)
  t180 = (v8421 - v8431)
  t181 = (v8451 + v8443)
  t182 = (v8473 - v8465)
  t183 = (v8495 - v8487)
  t184 = (v8515 - v8487)
  t185 = (v8538 - v8530)
  t186 = (v8570 + v8562)
  t187 = (v8700 - v8698)
  t188 = (v8737 + v8698)
  t189 = (v8753 - v8757)
  t190 = (v8767 + v8759)
  t191 = (v8783 - v8787)
  t192 = (v8797 + v8789)
  t193 = (v8815 - v8787)
  t194 = (v8835 + v8827)
  t195 = (v8845 * v8811)
  t196 = (v9065 * v9041)
  t197 = -(v9076)
  t198 = (v9210 - v9076)
  t199 = (v9270 + v9262)
  t200 = (v9322 + v3194)
  t201 = (v9324 + v9318)
  t202 = (v9385 + v9379)
  t203 = (v9792 - v9790)
  t204 = (v9842 * v9794)
  t205 = (v9849 + v9790)
  t206 = (v10203 + v8396)
  t207 = (v10359 * v10357)
  t208 = (v10365 >> 0x20)
  t209 = (v10374 >> 0x3c)
  t210 = (v10367 >> (zext<64>(extract<7:0>(v10376)) & 0x3f))
  t211 = (v10383 ^ v10361)
  t212 = (v10390 * v10357)
  t213 = (v10397 ^ v10301)
  t214 = concat(extract<63:8>(v10295), 0x0)
  t215 = (v10412 * v10401)
  t216 = (v10418 ^ v10301)
  t217 = (v10420 ^ v10414)
  t218 = (v10434 * v10401)
  t219 = (v10440 - v10436)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v2792)
  t305 = extract<55:48>(v2792)
  t306 = extract<47:40>(v2792)
  t307 = extract<39:32>(v2792)
  t308 = extract<31:24>(v2792)
  t309 = extract<23:16>(v2792)
  t310 = extract<15:8>(v2792)
  t311 = extract<63:56>(v3082)
  t312 = extract<55:48>(v3082)
  t313 = extract<47:40>(v3082)
  t314 = extract<39:32>(v3082)
  t315 = extract<31:24>(v3082)
  t316 = extract<23:16>(v3082)
  t317 = extract<15:8>(v3082)
  t318 = extract<63:56>(v3127)
  t319 = extract<55:48>(v3127)
  t320 = extract<47:40>(v3127)
  t321 = extract<39:32>(v3127)
  t322 = extract<31:24>(v3127)
  t323 = extract<23:16>(v3127)
  t324 = extract<15:8>(v3127)
  t325 = extract<63:56>(v3140)
  t326 = extract<55:48>(v3140)
  t327 = extract<47:40>(v3140)
  t328 = extract<39:32>(v3140)
  t329 = extract<31:24>(v3140)
  t330 = extract<23:16>(v3140)
  t331 = extract<15:8>(v3140)
  t332 = extract<63:56>(v3166)
  t333 = extract<55:48>(v3166)
  t334 = extract<47:40>(v3166)
  t335 = extract<39:32>(v3166)
  t336 = extract<31:24>(v3166)
  t337 = extract<23:16>(v3166)
  t338 = extract<15:8>(v3166)
  t339 = extract<63:56>(v3181)
  t340 = extract<55:48>(v3181)
  t341 = extract<47:40>(v3181)
  t342 = extract<39:32>(v3181)
  t343 = extract<31:24>(v3181)
  t344 = extract<23:16>(v3181)
  t345 = extract<15:8>(v3181)
  t346 = extract<63:56>(v3194)
  t347 = extract<55:48>(v3194)
  t348 = extract<47:40>(v3194)
  t349 = extract<39:32>(v3194)
  t350 = extract<31:24>(v3194)
  t351 = extract<23:16>(v3194)
  t352 = extract<15:8>(v3194)
  t353 = extract<63:56>(v3233)
  t354 = extract<55:48>(v3233)
  t355 = extract<47:40>(v3233)
  t356 = extract<39:32>(v3233)
  t357 = extract<31:24>(v3233)
  t358 = extract<23:16>(v3233)
  t359 = extract<15:8>(v3233)
  t360 = extract<63:56>(v3728)
  t361 = extract<55:48>(v3728)
  t362 = extract<47:40>(v3728)
  t363 = extract<39:32>(v3728)
  t364 = extract<31:24>(v3728)
  t365 = extract<23:16>(v3728)
  t366 = extract<15:8>(v3728)
  t367 = (extract<31:0>(v3940) - 0x2)
  t368 = extract<31:0>((v3728 + v3827))
  t369 = extract<31:24>((v3728 + v3827))
  t370 = extract<23:16>((v3728 + v3827))
  t371 = extract<15:8>((v3728 + v3827))
  t372 = (v4001 & 0x1fffffff)
  t373 = extract<31:24>(v4013)
  t374 = extract<23:16>(v4013)
  t375 = extract<15:8>(v4013)
  t376 = (v4001 - 0xd54a16b0)
  t377 = (v4030 + 0x5d06)
  t378 = extract<63:56>(v4040)
  t379 = extract<55:48>(v4040)
  t380 = extract<47:40>(v4040)
  t381 = extract<39:32>(v4040)
  t382 = extract<31:24>(v4039)
  t383 = extract<23:16>(v4039)
  t384 = extract<15:8>(v4039)
  t385 = (v3963 & 0x1fffffff)
  t386 = (0x1ffffffe - v4127)
  t387 = (extract<31:0>(v4083) + extract<31:0>(v4150))
  t388 = (v4168 - 0x1)
  t389 = (v4187 & 0x1fffffff)
  t390 = (0x1fffffff - v4198)
  t391 = (v4168 & 0x1fffffff)
  t392 = (v3963 + 0xfffc)
  t393 = (v4264 & 0x1fffffff)
  t394 = (v4273 - v4127)
  t395 = (v4187 + zext<?>(v4283))
  t396 = (v4291 & 0x1fffffff)
  t397 = (v4300 - v4198)
  t398 = extract<31:0>(v4333)
  t399 = (0x2 - v4013)
  t400 = (extract<31:0>(v4397) + extract<31:0>(v4421))
  t401 = (v4423 & 0x1fffffff)
  t402 = -(v4440)
  t403 = (((((((~(v4144) & ~(v4148)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)) - 0x1)
  t404 = zext<?>(v4512)
  t405 = extract<31:0>(v4794)
  t406 = zext<?>(v4850)
  t407 = (v4039 * v4851)
  t408 = (0xd54a16b0 + v4856)
  t409 = (v4863 + 0xffffa2fa)
  t410 = extract<15:8>(v4872)
  t411 = extract<15:0>(v4872)
  t412 = extract<31:0>((v4890 + v4395))
  t413 = (v4892 + 0x4)
  t414 = (v4895 * v4851)
  t415 = (v4001 >> 0xb)
  t416 = (v4960 + 0x7e1)
  t417 = (v4968 * v4851)
  t418 = extract<31:0>((0x7fe + v4954))
  t419 = (v4953 + 0x7fc)
  t420 = (v4987 & 0x7ff)
  t421 = (v4984 & 0x7ff)
  t422 = (extract<15:0>(v4998) - extract<15:0>(v5006))
  t423 = (extract<31:0>(v5039) + v4977)
  t424 = (v5041 << 0xb)
  t425 = (v5006 + v5050)
  t426 = (v5058 + 0xfffff800)
  t427 = extract<15:8>(v5067)
  t428 = extract<15:0>(v5067)
  t429 = (v7033 - v7040)
  t430 = (extract<31:0>(v7052) & extract<31:0>(v6980))
  t431 = extract<63:56>(v7055)
  t432 = extract<55:48>(v7055)
  t433 = extract<47:40>(v7055)
  t434 = extract<39:32>(v7055)
  t435 = extract<31:24>(v7054)
  t436 = extract<23:16>(v7054)
  t437 = extract<15:8>(v7054)
  t438 = extract<63:56>(v7817)
  t439 = extract<55:48>(v7817)
  t440 = extract<47:40>(v7817)
  t441 = extract<39:32>(v7817)
  t442 = extract<31:24>(v7817)
  t443 = extract<23:16>(v7817)
  t444 = extract<15:8>(v7817)
  t445 = extract<63:56>(v8396)
  t446 = extract<55:48>(v8396)
  t447 = extract<47:40>(v8396)
  t448 = extract<39:32>(v8396)
  t449 = extract<31:24>(v8396)
  t450 = extract<23:16>(v8396)
  t451 = extract<15:8>(v8396)
  t452 = extract<63:56>(v8404)
  t453 = extract<55:48>(v8404)
  t454 = extract<47:40>(v8404)
  t455 = extract<39:32>(v8404)
  t456 = extract<31:24>(v8404)
  t457 = extract<23:16>(v8404)
  t458 = extract<15:8>(v8404)
  t459 = extract<63:56>(v8646)
  t460 = extract<55:48>(v8646)
  t461 = extract<47:40>(v8646)
  t462 = extract<39:32>(v8646)
  t463 = extract<31:24>(v8646)
  t464 = extract<23:16>(v8646)
  t465 = extract<15:8>(v8646)
  t466 = extract<63:56>(v8741)
  t467 = extract<55:48>(v8741)
  t468 = extract<47:40>(v8741)
  t469 = extract<39:32>(v8741)
  t470 = extract<31:24>(v8741)
  t471 = extract<23:16>(v8741)
  t472 = extract<15:8>(v8741)
  t473 = extract<63:56>(v8910)
  t474 = extract<55:48>(v8910)
  t475 = extract<47:40>(v8910)
  t476 = extract<39:32>(v8910)
  t477 = extract<31:24>(v8910)
  t478 = extract<23:16>(v8910)
  t479 = extract<15:8>(v8910)
  t480 = extract<63:56>(v9300)
  t481 = extract<55:48>(v9300)
  t482 = extract<47:40>(v9300)
  t483 = extract<39:32>(v9300)
  t484 = extract<31:24>(v9300)
  t485 = extract<23:16>(v9300)
  t486 = extract<15:8>(v9300)
  t487 = extract<63:56>(v9393)
  t488 = extract<55:48>(v9393)
  t489 = extract<47:40>(v9393)
  t490 = extract<39:32>(v9393)
  t491 = extract<31:24>(v9393)
  t492 = extract<23:16>(v9393)
  t493 = extract<15:8>(v9393)
  t494 = extract<63:56>(v9853)
  t495 = extract<55:48>(v9853)
  t496 = extract<47:40>(v9853)
  t497 = extract<39:32>(v9853)
  t498 = extract<31:24>(v9853)
  t499 = extract<23:16>(v9853)
  t500 = extract<15:8>(v9853)
  t501 = extract<63:56>(v10265)
  t502 = extract<55:48>(v10265)
  t503 = extract<47:40>(v10265)
  t504 = extract<39:32>(v10265)
  t505 = extract<31:24>(v10265)
  t506 = extract<23:16>(v10265)
  t507 = extract<15:8>(v10265)
  t508 = extract<63:56>(v10295)
  t509 = extract<55:48>(v10295)
  t510 = extract<47:40>(v10295)
  t511 = extract<39:32>(v10295)
  t512 = extract<31:24>(v10295)
  t513 = extract<23:16>(v10295)
  t514 = extract<15:8>(v10295)
  t515 = extract<7:0>(v10436)
  t516 = (0x2 * extract<7:0>(v10436))
  t517 = (0x3 * extract<7:0>(v10436))
  t518 = (0x4 * extract<7:0>(v10436))
  t519 = (0x5 * extract<7:0>(v10436))
  t520 = (0x6 * extract<7:0>(v10436))
  t521 = (0x7 * extract<7:0>(v10436))
  t522 = (0x8 * extract<7:0>(v10436))
  t523 = (0x9 * extract<7:0>(v10436))
  t524 = (0xa * extract<7:0>(v10436))
  t525 = (0xb * extract<7:0>(v10436))
  t526 = (0xc * extract<7:0>(v10436))
  t527 = (0xd * extract<7:0>(v10436))
  t528 = (0xe * extract<7:0>(v10436))
  t529 = (0xf * extract<7:0>(v10436))
  t530 = (0x10 * extract<7:0>(v10436))
  t531 = (0x11 * extract<7:0>(v10436))
  t532 = (0x12 * extract<7:0>(v10436))
  t533 = (0x13 * extract<7:0>(v10436))
  t534 = (0x14 * extract<7:0>(v10436))
  t535 = (0x15 * extract<7:0>(v10436))
  t536 = (0x16 * extract<7:0>(v10436))
  t537 = (0x17 * extract<7:0>(v10436))
  t538 = (0x18 * extract<7:0>(v10436))
  t539 = (0x19 * extract<7:0>(v10436))
  t540 = (0x1a * extract<7:0>(v10436))
  t541 = (0x1b * extract<7:0>(v10436))
  t542 = (0x1c * extract<7:0>(v10436))
  t543 = (0x1d * extract<7:0>(v10436))
  t544 = (0x1e * extract<7:0>(v10436))
  t545 = (0x1f * extract<7:0>(v10436))
  t546 = (0x20 * extract<7:0>(v10436))
  t547 = (0x21 * extract<7:0>(v10436))
  t548 = (0x22 * extract<7:0>(v10436))
  t549 = (0x23 * extract<7:0>(v10436))
  t550 = (0x24 * extract<7:0>(v10436))
  t551 = (0x25 * extract<7:0>(v10436))
  t552 = (0x26 * extract<7:0>(v10436))
  t553 = (0x27 * extract<7:0>(v10436))
  t554 = (0x28 * extract<7:0>(v10436))
  t555 = (0x29 * extract<7:0>(v10436))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fe3c30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141657985: mov rbp, rsp
    rbp = v2770;

    // 0x14165798f: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1416579a5: imul rax, rcx
    rax = t1;

    // 0x1416579a9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1416579c8: imul r11, rcx
    r11 = t2;

    // 0x1416579cc: lea rsi, [r11 + rbp]
    rsi = t3;

    // 0x1416579d0: add rsi, -0x120
    rsi = t4;

    // 0x1416579d7: sub rsi, rdx
    rsi = t5;

    // 0x1416579e4: add rcx, rsi
    rcx = t6;

    // 0x141657a14: mov r10, rdi
    r10 = v2903;

    // 0x141657a32: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141657a97: or rdi, r10
    rdi = v2989;

    // 0x141657a9e: imul rcx, rdi
    rcx = v2848;

    // 0x141657aa2: add rsi, rax
    rsi = t7;

    // 0x141657aac: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141657ac3: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141657acc: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141657adb: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141657aea: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141657af9: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141657b01: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141657b10: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141657b3d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141657b5a: mov rdi, rcx
    rdi = v3246;

    // 0x141657b5d: mov r14, rcx
    r14 = v3246;

    // 0x141657b60: xor rdi, rsi
    rdi = v3248;

    // 0x141657b67: mov rcx, rdi
    rcx = v3261;

    // 0x141657b6e: mov rdx, rdi
    rdx = v3261;

    // 0x141657b82: mov r10, r14
    r10 = v3252;

    // 0x141657b85: xor r10, r9
    r10 = v3290;

    // 0x141657b8c: mov rcx, r10
    rcx = v3301;

    // 0x141657b93: mov r8, r10
    r8 = v3301;

    // 0x141657be0: mov rsi, r14
    rsi = v3252;

    // 0x141657be3: xor rsi, rdx
    rsi = v3407;

    // 0x141657bea: mov rcx, rsi
    rcx = v3418;

    // 0x141657bf1: mov rdi, rsi
    rdi = v3418;

    // 0x141657c05: mov r9, r8
    r9 = v3348;

    // 0x141657c3e: mov rsi, r14
    rsi = v3252;

    // 0x141657c41: xor rsi, rdx
    rsi = v3526;

    // 0x141657c48: mov rcx, rsi
    rcx = v3537;

    // 0x141657c4f: mov rdi, rsi
    rdi = v3537;

    // 0x141657c97: mov r9, qword ptr [rbp - 0x38]
    r9 = v2811;

    // 0x141657cb3: mov r10, rdx
    r10 = v3671;

    // 0x141657cc7: mov rdi, r14
    rdi = v3252;

    // 0x141657cca: xor rdi, rsi
    rdi = v3677;

    // 0x141657cd1: mov rcx, rdi
    rcx = v3699;

    // 0x141657cd8: mov rdx, rdi
    rdx = v3699;

    // 0x141657ce2: add r10, rax
    r10 = v2807;

    // 0x141657cfd: mov rsi, r14
    rsi = v3252;

    // 0x141657d00: xor rsi, rax
    rsi = v3758;

    // 0x141657d07: mov rcx, rsi
    rcx = v3769;

    // 0x141657d0e: mov rdi, rsi
    rdi = v3769;

    // 0x141657d43: imul r15, r8
    r15 = v3052;

    // 0x141657d66: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3880;

    // 0x141657d7d: add r11, r13
    r11 = v2824;

    // 0x141657d80: mov r8, r11
    r8 = v3940;

    // 0x141657d83: mov r15, r11
    r15 = v3940;

    // 0x141657d8a: sub r11d, esi
    r11 = t8;

    // 0x141657da2: lea ecx, [r10 + rsi]
    rcx = t9;

    // 0x141657da9: mov eax, ecx
    rax = t9;

    // 0x141657dab: and eax, r12d
    rax = t10;

    // 0x141657db4: mov eax, ecx
    rax = t9;

    // 0x141657db6: sub eax, r9d
    rax = t11;

    // 0x141657db9: add eax, 0x5d06
    rax = t12;

    // 0x141657dc5: shr r8, 0x3a
    r8 = t13;

    // 0x141657dc9: mov r14, rsi
    r14 = v3827;

    // 0x141657dd0: sub r8b, r14b
    r8 = v4059;

    // 0x141657dd3: shr r15, 0x1d
    r15 = t14;

    // 0x141657dd7: mov r10, rsi
    r10 = v3827;

    // 0x141657deb: mov r9d, r11d
    r9 = t8;

    // 0x141657dee: and r9d, r12d
    r9 = t15;

    // 0x141657df6: seta dil
    rdi = t16;

    // 0x141657e01: add r15d, edi
    r15 = t17;

    // 0x141657e04: mov edx, r15d
    rdx = t17;

    // 0x141657e07: sub edx, r10d
    rdx = t17;

    // 0x141657e0a: sub edx, ecx
    rdx = t18;

    // 0x141657e0c: mov esi, edx
    rsi = t18;

    // 0x141657e0e: and esi, r12d
    rsi = t19;

    // 0x141657e1c: seta bl
    rbx = t20;

    // 0x141657e26: sete r15b
    r15 = t21;

    // 0x141657e2a: and dil, r15b
    rdi = t22;

    // 0x141657e2d: or dil, bl
    rdi = t23;

    // 0x141657e30: add dil, r8b
    rdi = t24;

    // 0x141657e33: add r11d, 0xfffc
    r11 = t25;

    // 0x141657e3a: and r11d, r12d
    r11 = t26;

    // 0x141657e40: mov ebx, edx
    rbx = t18;

    // 0x141657e42: adc ebx, 0
    rbx = t27;

    // 0x141657e45: and ebx, r12d
    rbx = t28;

    // 0x141657e4d: sete r8b
    r8 = t29;

    // 0x141657e56: sub dil, cl
    rdi = t30;

    // 0x141657e5b: mov r11d, edi
    r11 = t31;

    // 0x141657e5e: adc r11b, 0
    r11 = t32;

    // 0x141657e62: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3728;

    // 0x141657e69: mov rax, rsi
    rax = v4360;

    // 0x141657e6c: shr rax, 0x3a
    rax = t33;

    // 0x141657e70: add al, r14b
    rax = v4364;

    // 0x141657e73: and r11b, 0x20
    r11 = t34;

    // 0x141657e77: shr r11b, 5
    r11 = t35;

    // 0x141657e7b: mov rcx, rsi
    rcx = v4360;

    // 0x141657e7e: mov r14, rsi
    r14 = v4360;

    // 0x141657e81: shr rcx, 0x1d
    rcx = t36;

    // 0x141657e88: mov esi, dword ptr [rbp - 0xc8]
    rsi = t10;

    // 0x141657e91: seta r15b
    r15 = t37;

    // 0x141657e95: add ecx, r15d
    rcx = t38;

    // 0x141657e98: add r10d, ecx
    r10 = t38;

    // 0x141657e9b: and r10d, r12d
    r10 = t39;

    // 0x141657ea1: seta bl
    rbx = t40;

    // 0x141657eaa: sete cl
    rcx = t41;

    // 0x141657ead: and r15b, cl
    r15 = t42;

    // 0x141657eb0: or r15b, bl
    r15 = t43;

    // 0x141657eb3: add r15b, al
    r15 = t44;

    // 0x141657eb6: shl rdx, 0x1d
    rdx = t45;

    // 0x141657eba: or r9, rdx
    r9 = t46;

    // 0x141657ec7: and rsi, r9
    rsi = t47;

    // 0x141657eca: movzx eax, dil
    rax = t48;

    // 0x141657ece: shl rax, 0x3a
    rax = t49;

    // 0x141657ed2: or rsi, rax
    rsi = t50;

    // 0x141657edf: mov rax, rsi
    rax = v4523;

    // 0x141657ee2: xor rax, r8
    rax = t51;

    // 0x141657ee5: imul rax, r8
    rax = t52;

    // 0x141657ee9: mov rcx, rax
    rcx = v4541;

    // 0x141657eec: shr rcx, 0x3c
    rcx = t53;

    // 0x141657ef0: mov rdx, rax
    rdx = v4541;

    // 0x141657ef3: shr rdx, 0x20
    rdx = t54;

    // 0x141657ef7: shr rdx, cl
    rdx = t55;

    // 0x141657efa: xor rdx, rax
    rdx = t56;

    // 0x141657f07: mov r9, rsi
    r9 = v4523;

    // 0x141657f0a: xor r9, rdi
    r9 = t57;

    // 0x141657f0d: imul r9, rdi
    r9 = t58;

    // 0x141657f11: mov rcx, r9
    rcx = v4588;

    // 0x141657f14: shr rcx, 0x3c
    rcx = t59;

    // 0x141657f18: mov rax, r9
    rax = v4588;

    // 0x141657f1b: shr rax, 0x20
    rax = t60;

    // 0x141657f1f: shr rax, cl
    rax = t61;

    // 0x141657f22: imul rdx, r8
    rdx = t62;

    // 0x141657f26: xor rax, r9
    rax = t63;

    // 0x141657f29: imul rax, rdi
    rax = t64;

    // 0x141657f2d: xor rdx, rax
    rdx = t65;

    // 0x141657f3a: mov r8, rsi
    r8 = v4523;

    // 0x141657f3d: xor r8, rdi
    r8 = t66;

    // 0x141657f40: imul r8, rdi
    r8 = t67;

    // 0x141657f44: mov rcx, r8
    rcx = v4650;

    // 0x141657f47: shr rcx, 0x3c
    rcx = t68;

    // 0x141657f4b: mov r9, r8
    r9 = v4650;

    // 0x141657f4e: shr r9, 0x20
    r9 = t69;

    // 0x141657f52: shr r9, cl
    r9 = t70;

    // 0x141657f5f: xor rcx, rdx
    rcx = t71;

    // 0x141657f62: xor r9, r8
    r9 = t72;

    // 0x141657f65: imul r9, rdi
    r9 = t73;

    // 0x141657f69: xor r9, rax
    r9 = t74;

    // 0x141657f76: xor rdx, r9
    rdx = t75;

    // 0x141657f79: or rdx, rcx
    rdx = t76;

    // 0x141657f86: xor rsi, rdi
    rsi = t77;

    // 0x141657f89: imul rsi, rdi
    rsi = t78;

    // 0x141657f8d: mov rcx, rsi
    rcx = v4731;

    // 0x141657f90: shr rcx, 0x3c
    rcx = t79;

    // 0x141657f94: mov r8, rsi
    r8 = v4731;

    // 0x141657f97: shr r8, 0x20
    r8 = t80;

    // 0x141657f9b: shr r8, cl
    r8 = t81;

    // 0x141657f9e: xor r8, rsi
    r8 = t82;

    // 0x141657fa1: imul r8, rdi
    r8 = t83;

    // 0x141657fa5: xor r8, rax
    r8 = t84;

    // 0x141657fb2: xor rax, r8
    rax = t85;

    // 0x141657fb5: and r15b, 0x20
    r15 = t86;

    // 0x141657fb9: shr r15b, 5
    r15 = t87;

    // 0x141657fbd: mov ecx, r15d
    rcx = t88;

    // 0x141657fc0: and cl, r11b
    rcx = t89;

    // 0x141657fc3: xor cl, r11b
    rcx = t90;

    // 0x141657fc6: or rax, rdx
    rax = t91;

    // 0x141657fc9: not cl
    rcx = t92;

    // 0x141657fcb: setne al
    rax = t93;

    // 0x141657fce: and al, cl
    rax = t94;

    // 0x141657fd0: and r15b, al
    r15 = t95;

    // 0x141657fd6: movzx eax, r15b
    rax = t96;

    // 0x141657fda: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4040;

    // 0x141657fe1: imul edx, eax
    rdx = t97;

    // 0x141657fe4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3922;

    // 0x141657feb: add ecx, edx
    rcx = t98;

    // 0x141657fed: add ecx, 0xffffa2fa
    rcx = t99;

    // 0x141657ff3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3888;

    // 0x141657ff7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3907;

    // 0x141657fff: mov rcx, qword ptr [rbp - 8]
    rcx = v3827;

    // 0x141658003: lea edx, [rcx + r14]
    rdx = t100;

    // 0x141658007: add edx, 4
    rdx = t101;

    // 0x141658014: mov r9, qword ptr [rbp - 0x38]
    r9 = v2811;

    // 0x14165801b: mov r8, qword ptr [rbp - 0x28]
    r8 = v3014;

    // 0x14165802f: imul rcx, qword ptr [rbp - 0x40]
    rcx = v4927;

    // 0x141658034: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3861;

    // 0x14165803b: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4941;

    // 0x141658040: imul edx, eax
    rdx = t102;

    // 0x141658043: mov esi, dword ptr [rbp - 0x20]
    rsi = t9;

    // 0x141658046: shr esi, 0xb
    rsi = t103;

    // 0x141658049: add esi, 0x7e1
    rsi = t104;

    // 0x14165804f: imul esi, eax
    rsi = t105;

    // 0x141658052: mov ebx, esi
    rbx = t105;

    // 0x141658054: lea eax, [rdx + 0x7fe]
    rax = t106;

    // 0x14165805a: add edx, 0x7fc
    rdx = t107;

    // 0x141658065: and edx, esi
    rdx = t108;

    // 0x141658067: and eax, esi
    rax = t109;

    // 0x141658078: seta sil
    rsi = t110;

    // 0x14165807c: add esi, ebx
    rsi = t111;

    // 0x14165807e: shl esi, 0xb
    rsi = t112;

    // 0x141658081: add eax, esi
    rax = t113;

    // 0x141658083: add eax, 0xfffff800
    rax = t114;

    // 0x14165808c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2948;

    // 0x141658093: mov rsi, rdx
    rsi = v5081;

    // 0x141658111: mov rcx, r11
    rcx = v5014;

    // 0x141658114: mov r15, r11
    r15 = v5014;

    // 0x14165813b: mov r8, qword ptr [rbp - 0x80]
    r8 = v3179;

    // 0x14165813f: mov rbx, r8
    rbx = v5255;

    // 0x141658142: xor rbx, r11
    rbx = v5253;

    // 0x141658149: mov rcx, rbx
    rcx = v5266;

    // 0x141658150: mov r13, rbx
    r13 = v5266;

    // 0x141658167: mov r14, r8
    r14 = v5255;

    // 0x14165816a: xor r14, rbx
    r14 = v5302;

    // 0x141658171: mov rcx, r14
    rcx = v5313;

    // 0x141658178: mov r12, r14
    r12 = v5313;

    // 0x14165818d: mov r9, qword ptr [rbp - 0x60]
    r9 = v2903;

    // 0x14165819c: mov rbx, qword ptr [r10 + r11]
    rbx = t115;

    // 0x1416581a3: mov r10, qword ptr [rbp - 0x40]
    r10 = v3835;

    // 0x1416581a7: imul rdi, r10
    rdi = v5152;

    // 0x1416581ae: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2935;

    // 0x1416581b6: sub rbx, r11
    rbx = t116;

    // 0x1416581b9: sub rbx, rdi
    rbx = v5395;

    // 0x1416581bc: add rdi, r11
    rdi = v5363;

    // 0x1416581d1: imul rax, r10
    rax = v5184;

    // 0x141658205: mov r11, r8
    r11 = v5255;

    // 0x141658208: xor r11, r10
    r11 = v5495;

    // 0x14165820f: mov rcx, r11
    rcx = v5506;

    // 0x141658216: mov rbx, r11
    rbx = v5506;

    // 0x141658245: mov r12, r10
    r12 = v5581;

    // 0x141658259: xor r8, r10
    r8 = v5596;

    // 0x141658260: mov rcx, r8
    rcx = v5605;

    // 0x141658267: mov rbx, r8
    rbx = v5605;

    // 0x14165829e: imul rdx, rcx
    rdx = v5245;

    // 0x1416582a2: mov r11, rcx
    r11 = v5684;

    // 0x1416582a5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5194;

    // 0x1416582a9: mov rsi, qword ptr [rbp - 8]
    rsi = v5087;

    // 0x1416582b3: sub rdx, rax
    rdx = v5709;

    // 0x1416582d8: mov r12, qword ptr [rbp - 0x38]
    r12 = v2811;

    // 0x141658350: add rdi, rdx
    rdi = v5831;

    // 0x14165835a: adc r8, rcx
    r8 = v5852;

    // 0x141658371: mov r8, qword ptr [rbp - 0x28]
    r8 = v3014;

    // 0x141658392: mov r13, qword ptr [rbp - 0x88]
    r13 = v5216;

    // 0x141658399: mov rbx, r13
    rbx = v5947;

    // 0x1416583ac: imul r14, r11
    r14 = v5961;

    // 0x1416583b0: mov rdi, rsi
    rdi = v5699;

    // 0x1416583b9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3835;

    // 0x1416583bd: imul r10, rdx
    r10 = v5930;

    // 0x1416583c4: mov r9, qword ptr [rbp - 0x68]
    r9 = v2935;

    // 0x1416583cc: sub rcx, r10
    rcx = v5983;

    // 0x1416583fd: imul rcx, rdx
    rcx = v6059;

    // 0x141658401: mov r8, rdx
    r8 = v5991;

    // 0x141658414: mov r14, r13
    r14 = v5947;

    // 0x14165842a: imul r15, r11
    r15 = v6102;

    // 0x14165843c: mov rax, qword ptr [rbp - 0x50]
    rax = v5457;

    // 0x141658440: add rax, rdx
    rax = v6141;

    // 0x14165844a: add r10, rdx
    r10 = v6141;

    // 0x141658451: add rdx, rcx
    rdx = v6141;

    // 0x141658458: sub rbx, rcx
    rbx = v6133;

    // 0x141658496: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3153;

    // 0x1416584ad: mov r15, qword ptr [rbp - 0x60]
    r15 = v2903;

    // 0x1416584b5: add rcx, rdi
    rcx = v6272;

    // 0x1416584ea: mov rdi, r13
    rdi = v5947;

    // 0x1416584f0: mov rdx, rax
    rdx = v6334;

    // 0x141658500: imul rcx, r8
    rcx = v6324;

    // 0x141658524: imul rdi, r11
    rdi = v6394;

    // 0x141658532: sub rcx, rax
    rcx = v6414;

    // 0x141658542: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2948;

    // 0x14165854c: add rdx, rax
    rdx = v6446;

    // 0x141658553: add rdx, rdi
    rdx = v6454;

    // 0x14165856d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5162;

    // 0x14165858f: sub rcx, rdi
    rcx = v6542;

    // 0x1416585a2: add rax, rdi
    rax = v6568;

    // 0x1416585b6: add rcx, rsi
    rcx = v6586;

    // 0x1416585ca: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3127;

    // 0x1416585ce: mov rdi, rdx
    rdi = v6619;

    // 0x1416585d1: xor rdi, rsi
    rdi = t117;

    // 0x1416585d4: imul rdi, rsi
    rdi = t118;

    // 0x1416585d8: mov rcx, rdi
    rcx = v6630;

    // 0x1416585db: shr rcx, 0x3c
    rcx = t119;

    // 0x1416585df: mov rax, rdi
    rax = v6630;

    // 0x1416585e2: shr rax, 0x20
    rax = t120;

    // 0x1416585e6: shr rax, cl
    rax = t121;

    // 0x1416585e9: xor rax, rdi
    rax = t122;

    // 0x1416585f6: mov rbx, rdx
    rbx = v6619;

    // 0x1416585f9: xor rbx, r9
    rbx = t123;

    // 0x1416585fc: imul rbx, r9
    rbx = t124;

    // 0x141658600: mov rcx, rbx
    rcx = v6677;

    // 0x141658603: shr rcx, 0x3c
    rcx = t125;

    // 0x141658607: mov rdi, rbx
    rdi = v6677;

    // 0x14165860a: shr rdi, 0x20
    rdi = t126;

    // 0x14165860e: shr rdi, cl
    rdi = t127;

    // 0x141658611: imul rax, rsi
    rax = t128;

    // 0x141658615: xor rdi, rbx
    rdi = t129;

    // 0x141658618: imul rdi, r9
    rdi = t130;

    // 0x14165861c: xor rax, rdi
    rax = t131;

    // 0x141658629: mov rbx, rdx
    rbx = v6619;

    // 0x14165862c: xor rbx, r9
    rbx = t132;

    // 0x14165862f: imul rbx, r9
    rbx = t133;

    // 0x141658633: mov rcx, rbx
    rcx = v6739;

    // 0x141658636: shr rcx, 0x3c
    rcx = t134;

    // 0x14165863a: mov r14, rbx
    r14 = v6739;

    // 0x14165863d: shr r14, 0x20
    r14 = t135;

    // 0x141658641: shr r14, cl
    r14 = t136;

    // 0x14165864e: add rsi, rax
    rsi = t137;

    // 0x141658651: xor r14, rbx
    r14 = t138;

    // 0x141658654: imul r14, r9
    r14 = t139;

    // 0x141658658: xor r14, rdi
    r14 = t140;

    // 0x141658665: xor r9, r14
    r9 = t141;

    // 0x141658672: mov rbx, rdx
    rbx = v6619;

    // 0x141658675: mov r11, rdx
    r11 = v6619;

    // 0x141658678: xor rbx, rax
    rbx = t142;

    // 0x14165867b: imul rbx, rax
    rbx = t143;

    // 0x14165867f: mov rcx, rbx
    rcx = v6818;

    // 0x141658682: shr rcx, 0x3c
    rcx = t144;

    // 0x141658686: mov r14, rbx
    r14 = v6818;

    // 0x141658689: shr r14, 0x20
    r14 = t145;

    // 0x14165868d: shr r14, cl
    r14 = t146;

    // 0x141658690: xor r14, rbx
    r14 = t147;

    // 0x141658693: imul r14, rax
    r14 = t148;

    // 0x141658697: xor r14, rdi
    r14 = t149;

    // 0x1416586a4: xor rcx, r14
    rcx = t150;

    // 0x1416586a7: mov r8, r12
    r8 = v5752;

    // 0x1416586c0: mov rax, qword ptr [rbp - 0x10]
    rax = v6021;

    // 0x1416586cf: mov rax, qword ptr [rbp - 8]
    rax = v6205;

    // 0x1416586de: or rcx, r9
    rcx = t151;

    // 0x1416586e1: sete r15b
    r15 = t152;

    // 0x1416586ef: mov rbx, r11
    rbx = v6809;

    // 0x1416586f2: xor rbx, r9
    rbx = t153;

    // 0x1416586f5: imul rbx, r9
    rbx = t154;

    // 0x1416586f9: mov rcx, rbx
    rcx = v6993;

    // 0x1416586fc: shr rcx, 0x3c
    rcx = t155;

    // 0x141658700: mov r12, rbx
    r12 = v6993;

    // 0x141658703: shr r12, 0x20
    r12 = t156;

    // 0x141658707: shr r12, cl
    r12 = t157;

    // 0x14165870a: xor r12, rbx
    r12 = t158;

    // 0x14165870d: imul r12, r9
    r12 = t159;

    // 0x141658711: xor r12, rdi
    r12 = t160;

    // 0x141658726: sete al
    rax = t161;

    // 0x141658729: and eax, r15d
    rax = t162;

    // 0x14165873a: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3252;

    // 0x141658741: mov rbx, r14
    rbx = v7075;

    // 0x141658744: xor rbx, rdi
    rbx = v7073;

    // 0x14165874b: mov rcx, rbx
    rcx = v7086;

    // 0x141658752: mov r9, rbx
    r9 = v7086;

    // 0x141658759: shr r9, cl
    r9 = v7101;

    // 0x141658766: mov r13, r14
    r13 = v7075;

    // 0x141658769: xor r13, r15
    r13 = v7115;

    // 0x141658770: mov rcx, r13
    rcx = v7126;

    // 0x141658777: mov r12, r13
    r12 = v7126;

    // 0x14165878f: imul rsi, rax
    rsi = t163;

    // 0x141658796: mov r8, qword ptr [rbp - 0x68]
    r8 = v2935;

    // 0x1416587ab: sub rdi, rsi
    rdi = t164;

    // 0x1416587d3: mov rax, r14
    rax = v7075;

    // 0x1416587d6: xor rax, rbx
    rax = v7243;

    // 0x1416587dd: mov rcx, rax
    rcx = v7254;

    // 0x1416587e4: mov r12, rax
    r12 = v7254;

    // 0x1416587ee: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5411;

    // 0x1416587f5: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5430;

    // 0x1416587fc: mov r11, qword ptr [rbp - 0x80]
    r11 = v3179;

    // 0x141658843: mov rbx, r14
    rbx = v7075;

    // 0x141658846: xor rbx, rax
    rbx = v7350;

    // 0x14165884d: mov rcx, rbx
    rcx = v7361;

    // 0x141658854: mov r12, rbx
    r12 = v7361;

    // 0x14165885e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5735;

    // 0x141658865: mov r11, qword ptr [rbp - 0x128]
    r11 = v6145;

    // 0x141658871: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6926;

    // 0x14165889e: mov r10, rax
    r10 = v7458;

    // 0x1416588af: mov rdx, r14
    rdx = v7075;

    // 0x1416588b2: xor rdx, rax
    rdx = v7478;

    // 0x1416588b9: mov rcx, rdx
    rcx = v7489;

    // 0x1416588c0: mov r8, rdx
    r8 = v7489;

    // 0x1416588db: add rdi, rsi
    rdi = v7177;

    // 0x1416588de: mov rdx, r8
    rdx = v7529;

    // 0x1416588e1: sub rdx, rdi
    rdx = t165;

    // 0x1416588ee: mov rax, r14
    rax = v7075;

    // 0x1416588f1: xor rax, rsi
    rax = v7565;

    // 0x1416588f8: mov rcx, rax
    rcx = v7576;

    // 0x1416588ff: mov r9, rax
    r9 = v7576;

    // 0x141658902: mov r8, rax
    r8 = v7576;

    // 0x141658916: add rax, rdx
    rax = t166;

    // 0x14165892f: add rax, rdi
    rax = v7547;

    // 0x141658932: mov rcx, r9
    rcx = v7628;

    // 0x141658935: sub rcx, rax
    rcx = t167;

    // 0x141658942: add rdx, rcx
    rdx = t168;

    // 0x14165894f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3179;

    // 0x141658953: mov r8, rbx
    r8 = v7680;

    // 0x141658956: xor r8, rsi
    r8 = v7678;

    // 0x14165895d: mov rcx, r8
    rcx = v7691;

    // 0x141658964: mov rdi, r8
    rdi = v7691;

    // 0x14165897b: mov r9, rbx
    r9 = v7680;

    // 0x14165897e: xor r9, r8
    r9 = v7727;

    // 0x141658985: mov rcx, r9
    rcx = v7738;

    // 0x14165898c: mov r10, r9
    r10 = v7738;

    // 0x1416589a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3835;

    // 0x1416589b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v2903;

    // 0x1416589ba: lea r8, [rax + rdx]
    r8 = v7650;

    // 0x1416589cc: sub rsi, r8
    rsi = t169;

    // 0x1416589ff: mov r9, rbx
    r9 = v7680;

    // 0x141658a02: xor r9, r8
    r9 = v7880;

    // 0x141658a09: mov rcx, r9
    rcx = v7891;

    // 0x141658a10: mov r10, r9
    r10 = v7891;

    // 0x141658a17: shr r10, cl
    r10 = v7906;

    // 0x141658a1a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6176;

    // 0x141658a1e: mov r15, qword ptr [rbp - 0x90]
    r15 = v6286;

    // 0x141658a25: mov r12, qword ptr [rbp - 8]
    r12 = v6951;

    // 0x141658a4b: mov r15, r8
    r15 = v7972;

    // 0x141658a5f: mov r9, rbx
    r9 = v7680;

    // 0x141658a62: xor r9, r8
    r9 = v7987;

    // 0x141658a69: mov rcx, r9
    rcx = v7998;

    // 0x141658a70: mov r10, r9
    r10 = v7998;

    // 0x141658a84: mov r12, qword ptr [rbp - 0x88]
    r12 = v6466;

    // 0x141658a8b: mov r13, qword ptr [rbp - 0x130]
    r13 = v6598;

    // 0x141658ace: mov r10, rbx
    r10 = v7680;

    // 0x141658ad1: xor r10, r9
    r10 = v8106;

    // 0x141658ad8: mov rcx, r10
    rcx = v8117;

    // 0x141658adf: mov r11, r10
    r11 = v8117;

    // 0x141658af7: mov rdi, r11
    rdi = v8157;

    // 0x141658afa: sub rdi, rax
    rdi = t170;

    // 0x141658afd: sub rdi, rdx
    rdi = v8177;

    // 0x141658b00: sub rdi, rsi
    rdi = v8185;

    // 0x141658b0d: xor rbx, r9
    rbx = v8201;

    // 0x141658b14: mov rcx, rbx
    rcx = v8210;

    // 0x141658b1b: mov r11, rbx
    r11 = v8210;

    // 0x141658b2f: add rcx, rdi
    rcx = t171;

    // 0x141658b47: mov rdi, r11
    rdi = v8260;

    // 0x141658b4a: sub rdi, rax
    rdi = t172;

    // 0x141658b4d: sub rdi, rdx
    rdi = v8280;

    // 0x141658b5b: sub rdi, rsi
    rdi = v8288;

    // 0x141658b5e: sub rdi, rcx
    rdi = v8309;

    // 0x141658b6b: add rax, rdi
    rax = t173;

    // 0x141658b6e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7817;

    // 0x141658b72: add rbx, qword ptr [rbp - 0x110]
    rbx = t174;

    // 0x141658b79: add rbx, rsi
    rbx = v8337;

    // 0x141658b7c: add rbx, rcx
    rbx = v8345;

    // 0x141658b7f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5695;

    // 0x141658b8a: mov r13, rcx
    r13 = v8363;

    // 0x141658b97: add rbx, rcx
    rbx = t175;

    // 0x141658b9f: add rbx, rcx
    rbx = t176;

    // 0x141658ba2: add rbx, rax
    rbx = v8388;

    // 0x141658ba5: mov r14, rbx
    r14 = v8396;

    // 0x141658bac: mov r9, qword ptr [rbp - 0x158]
    r9 = v2792;

    // 0x141658bb3: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3140;

    // 0x141658bba: sub r9, rdx
    r9 = t177;

    // 0x141658bbd: mov rax, qword ptr [rbp - 0x20]
    rax = v7055;

    // 0x141658bc1: imul rax, r9
    rax = t178;

    // 0x141658bc5: add rdx, rax
    rdx = t179;

    // 0x141658bc8: sub r9, rax
    r9 = t180;

    // 0x141658bd5: add rax, r9
    rax = t181;

    // 0x141658bdd: add rdx, rax
    rdx = v8435;

    // 0x141658be0: mov r10, qword ptr [rbp - 0x150]
    r10 = v3082;

    // 0x141658be7: sub r10, rdx
    r10 = t182;

    // 0x141658bef: add rdx, r10
    rdx = v8465;

    // 0x141658bfc: sub rcx, rdx
    rcx = t183;

    // 0x141658bff: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7784;

    // 0x141658c11: mov r11, qword ptr [rbp - 0x38]
    r11 = v2811;

    // 0x141658c18: sub rsi, rdx
    rsi = t184;

    // 0x141658c1b: add rdx, rcx
    rdx = v8487;

    // 0x141658c28: sub rdi, rdx
    rdi = t185;

    // 0x141658c2b: mov r15, qword ptr [rbp - 0x70]
    r15 = v7840;

    // 0x141658c33: sub rsi, rcx
    rsi = v8522;

    // 0x141658c36: sub rsi, rdi
    rsi = v8554;

    // 0x141658c43: add r8, rsi
    r8 = t186;

    // 0x141658c46: add r10, rax
    r10 = v8461;

    // 0x141658c49: mov rax, r9
    rax = v8443;

    // 0x141658c4c: sub rax, r10
    rax = v8588;

    // 0x141658c4f: sub rax, rcx
    rax = v8590;

    // 0x141658c52: add rdx, rdi
    rdx = v8530;

    // 0x141658c55: sub rax, rdi
    rax = v8598;

    // 0x141658c5c: add rdx, r8
    rdx = v8606;

    // 0x141658c5f: sub rax, r8
    rax = v8614;

    // 0x141658c66: add rax, rdx
    rax = v8626;

    // 0x141658c69: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2673;

    // 0x141658c84: or r11, qword ptr [rbp - 0x170]
    r11 = v2873;

    // 0x141658c8b: mov rax, qword ptr [rbp - 0x160]
    rax = v3114;

    // 0x141658c92: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3127;

    // 0x141658c96: sub rcx, rax
    rcx = t187;

    // 0x141658c99: mov r10, r12
    r10 = v8298;

    // 0x141658c9c: or r10, r13
    r10 = v8374;

    // 0x141658ca3: or r11, r10
    r11 = v8691;

    // 0x141658ca6: imul r11, rcx
    r11 = v8702;

    // 0x141658caa: add r11, rax
    r11 = t188;

    // 0x141658cb7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3153;

    // 0x141658cc2: mov r8, qword ptr [rbp - 0x168]
    r8 = v3166;

    // 0x141658cc9: sub rcx, r8
    rcx = t189;

    // 0x141658cd6: add rax, rcx
    rax = t190;

    // 0x141658ceb: lea rcx, [r8 + rax]
    rcx = v8757;

    // 0x141658cef: sub rdx, rcx
    rdx = t191;

    // 0x141658cfc: add r9, rdx
    r9 = t192;

    // 0x141658d15: sub rsi, rcx
    rsi = t193;

    // 0x141658d18: sub rsi, r9
    rsi = v8819;

    // 0x141658d25: add rdi, rsi
    rdi = t194;

    // 0x141658d28: mov rsi, r8
    rsi = v8757;

    // 0x141658d2b: imul rsi, rdx
    rsi = t195;

    // 0x141658d2f: add rax, r9
    rax = v8807;

    // 0x141658d32: sub rsi, rax
    rsi = v8847;

    // 0x141658d35: add r9, rcx
    r9 = v8787;

    // 0x141658d43: sub rsi, rdi
    rsi = v8859;

    // 0x141658d46: add r9, rdi
    r9 = v8867;

    // 0x141658d4d: add r9, rsi
    r9 = v8898;

    // 0x141658d5a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2811;

    // 0x141658d61: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3179;

    // 0x141658d65: sub rax, rsi
    rax = v8922;

    // 0x141658d86: sub rax, rsi
    rax = v8955;

    // 0x141658d89: sub rax, rcx
    rax = v8962;

    // 0x141658d9d: mov r13, r15
    r13 = v8548;

    // 0x141658da0: add r14, rcx
    r14 = v8949;

    // 0x141658dae: mov r15, r10
    r15 = v8712;

    // 0x141658db5: add r14, rax
    r14 = v9002;

    // 0x141658dba: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3181;

    // 0x141658dc1: sub rcx, rax
    rcx = v9039;

    // 0x141658dc4: mov r8, qword ptr [rbp - 0x18]
    r8 = v7185;

    // 0x141658dc8: or r8, qword ptr [rbp - 0x20]
    r8 = v7055;

    // 0x141658dcc: or r8, qword ptr [rbp - 0x10]
    r8 = v9051;

    // 0x141658dd0: or r8, rbx
    r8 = v9058;

    // 0x141658dd3: imul r8, rcx
    r8 = t196;

    // 0x141658dd7: add r8, rax
    r8 = v9072;

    // 0x141658de4: mov rdi, rsi
    rdi = v8929;

    // 0x141658de7: xor rdi, rax
    rdi = v9084;

    // 0x141658dee: mov rcx, rdi
    rcx = v9095;

    // 0x141658df5: mov rdx, rdi
    rdx = v9095;

    // 0x141658e06: mov rdi, rsi
    rdi = v8929;

    // 0x141658e09: mov r10, rsi
    r10 = v8929;

    // 0x141658e16: xor rdi, rbx
    rdi = v9139;

    // 0x141658e1d: mov rcx, rdi
    rcx = v9148;

    // 0x141658e24: mov rax, rdi
    rax = v9148;

    // 0x141658e57: sub r10, r8
    r10 = t197;

    // 0x141658e5e: sub rsi, r8
    rsi = t197;

    // 0x141658e61: sub rsi, r10
    rsi = v9226;

    // 0x141658e68: sub rcx, r8
    rcx = t198;

    // 0x141658e6b: sub rcx, r10
    rcx = v9246;

    // 0x141658e6e: sub rcx, rsi
    rcx = v9254;

    // 0x141658e7b: add rax, rcx
    rax = t199;

    // 0x141658e7e: add r10, r8
    r10 = v9076;

    // 0x141658e81: add r10, rsi
    r10 = v9280;

    // 0x141658e89: add r10, rax
    r10 = v9288;

    // 0x141658e96: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2948;

    // 0x141658eb9: add rdx, qword ptr [rbp - 0x108]
    rdx = t200;

    // 0x141658ec0: add rdx, rcx
    rdx = t201;

    // 0x141658ec3: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3383;

    // 0x141658eca: or rsi, qword ptr [rbp - 0x180]
    rsi = v3615;

    // 0x141658ed1: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2989;

    // 0x141658ed8: or rcx, r13
    rcx = v9349;

    // 0x141658edb: or rcx, r15
    rcx = v9351;

    // 0x141658ede: or rcx, qword ptr [rbp - 0x188]
    rcx = v9358;

    // 0x141658ee5: or rcx, rsi
    rcx = v9365;

    // 0x141658ee8: imul rcx, rdx
    rcx = v9332;

    // 0x141658ef9: add r15, rcx
    r15 = t202;

    // 0x141658efc: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3220;

    // 0x141658f03: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5831;

    // 0x141658f0a: sub r13, rcx
    r13 = v9403;

    // 0x141658f0d: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3207;

    // 0x141658f14: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5852;

    // 0x141658f18: sbb rbx, rdx
    rbx = v9415;

    // 0x141658f1b: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x141658f33: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2935;

    // 0x141658f50: mov r11, r13
    r11 = v9480;

    // 0x141658f53: add r11, rcx
    r11 = v9401;

    // 0x141658f56: mov r8, rbx
    r8 = v9465;

    // 0x141658f5c: mov rbx, rdx
    rbx = v9413;

    // 0x141658f67: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2903;

    // 0x141658f7f: mov rax, qword ptr [rbp - 0xa0]
    rax = v7972;

    // 0x141658f8a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5763;

    // 0x141658f91: sub rsi, rcx
    rsi = v9562;

    // 0x141658f9e: sbb rdx, rbx
    rdx = v9572;

    // 0x141658fa1: sub rsi, r13
    rsi = v9564;

    // 0x141658fa4: mov rdi, rsi
    rdi = v9582;

    // 0x141658fa7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9465;

    // 0x141658fab: sbb rdx, rcx
    rdx = v9574;

    // 0x141658fae: mov rsi, rdx
    rsi = v9594;

    // 0x141658fd3: add r11, rdx
    r11 = v9628;

    // 0x141658ff4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5581;

    // 0x141658ffd: add rdx, r13
    rdx = v9480;

    // 0x141659013: sbb rsi, r9
    rsi = v9723;

    // 0x141659026: add rdx, r11
    rdx = v9632;

    // 0x14165903c: mov rax, qword ptr [rbp - 0x108]
    rax = v3194;

    // 0x141659043: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3233;

    // 0x14165904a: sub rcx, rax
    rcx = t203;

    // 0x14165904d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7055;

    // 0x141659051: mov r10, qword ptr [rbp - 0x70]
    r10 = v7840;

    // 0x141659055: or rdx, r10
    rdx = v9802;

    // 0x141659058: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7185;

    // 0x14165905c: or rdx, rdi
    rdx = v9806;

    // 0x14165905f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8712;

    // 0x141659063: or rdx, rbx
    rdx = v9815;

    // 0x141659066: mov r8, qword ptr [rbp - 0x10]
    r8 = v7458;

    // 0x14165906a: or rdx, r8
    rdx = v9824;

    // 0x14165906d: mov r9, qword ptr [rbp - 0x40]
    r9 = v7784;

    // 0x141659071: or rdx, r9
    rdx = v9833;

    // 0x141659074: imul rdx, rcx
    rdx = t204;

    // 0x141659078: add rdx, rax
    rdx = t205;

    // 0x141659098: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7628;

    // 0x14165909f: sub rdx, rcx
    rdx = v9886;

    // 0x1416590b3: add rax, rcx
    rax = v9882;

    // 0x1416590c0: sub rcx, rax
    rcx = v9918;

    // 0x1416590c7: mov rdx, qword ptr [rbp - 8]
    rdx = v8157;

    // 0x1416590cb: sub rdx, rax
    rdx = v9932;

    // 0x1416590ce: sub rdx, rcx
    rdx = v9934;

    // 0x1416590d1: mov rsi, rdx
    rsi = v9942;

    // 0x1416590e9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8260;

    // 0x1416590f0: sub rsi, rax
    rsi = v9966;

    // 0x1416590f3: sub rsi, rcx
    rsi = v9968;

    // 0x1416590f6: sub rsi, rdx
    rsi = v9976;

    // 0x1416590f9: mov r11, rsi
    r11 = v9984;

    // 0x14165910e: add rax, qword ptr [rbp - 0x110]
    rax = v3101;

    // 0x141659115: add rax, rcx
    rax = v10008;

    // 0x141659118: add rax, rdx
    rax = v10016;

    // 0x141659128: add rcx, rsi
    rcx = v10034;

    // 0x141659133: mov rax, rdi
    rax = v9813;

    // 0x141659164: lea rcx, [rdi + rax]
    rcx = v10085;

    // 0x14165916c: sub rdi, rcx
    rdi = v10081;

    // 0x141659179: add rdx, rdi
    rdx = v10101;

    // 0x141659180: sub rdi, rdx
    rdi = v10093;

    // 0x14165918d: add rsi, rdi
    rsi = v10123;

    // 0x141659194: sub rdi, rsi
    rdi = v10115;

    // 0x141659197: add rdi, rax
    rdi = v10085;

    // 0x14165919e: mov rax, r11
    rax = v10065;

    // 0x1416591a1: add rax, qword ptr [rbp - 0xe8]
    rax = v3153;

    // 0x1416591a8: add rax, rcx
    rax = v10159;

    // 0x1416591ab: add rax, rdx
    rax = v10167;

    // 0x1416591ae: add rax, rsi
    rax = v10175;

    // 0x1416591b1: add rax, rdi
    rax = v10183;

    // 0x1416591b4: mov rcx, rax
    rcx = v10191;

    // 0x1416591c4: add rax, qword ptr [rbp - 0x28]
    rax = t206;

    // 0x1416591cf: pop rbp
    rbp = v2057;

    // 0x14048a0d9: mov rsp, r12
    rsp = v9425;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8646;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8741;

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
    r9 = v8910;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9029;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9300;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9393;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9853;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e5c2: mov rax, rcx
    rax = v10245;

    // 0x14010e5c5: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14010e5cf: mov r9, rdx
    r9 = v10301;

    // 0x14010e5d2: imul r9, r8
    r9 = t207;

    // 0x14010e5d6: mov r10, r9
    r10 = v10361;

    // 0x14010e5d9: shr r10, 0x20
    r10 = t208;

    // 0x14010e5dd: mov rcx, r9
    rcx = v10361;

    // 0x14010e5e0: shr rcx, 0x3c
    rcx = t209;

    // 0x14010e5e4: shr r10, cl
    r10 = t210;

    // 0x14010e5e7: xor r10, r9
    r10 = t211;

    // 0x14010e5ea: imul r10, r8
    r10 = t212;

    // 0x14010e5ee: xor r10, rdx
    r10 = t213;

    // 0x14010e5f1: mov bl, byte ptr [rax + 8]
    rbx = t214;

    // 0x14010e5f4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14010e607: imul rax, r10
    rax = t215;

    // 0x14010e615: xor rcx, rdx
    rcx = t216;

    // 0x14010e618: xor rcx, rax
    rcx = t217;

    // 0x14010e625: imul rax, r10
    rax = t218;

    // 0x14010e630: sub rdx, rax
    rdx = t219;

    // 0x14010e633: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x14048c45a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fe3c41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fe3c52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141657984: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141657994: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t304;
    *(uint8_t*)0x7fff001fecde = t305;
    *(uint8_t*)0x7fff001fecdd = t306;
    *(uint8_t*)0x7fff001fecdc = t307;
    *(uint8_t*)0x7fff001fecdb = t308;
    *(uint8_t*)0x7fff001fecda = t309;
    *(uint8_t*)0x7fff001fecd9 = t310;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x1416579f3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7e3eab0e14c21cf3;

    // 0x1416579fa: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2873;

    // 0x141657a0d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7e3eab0e14c21cf4;

    // 0x141657a17: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2903;

    // 0x141657a27: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x8e41fbe73f963a84;

    // 0x141657a2e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2935;

    // 0x141657a3a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2948;

    // 0x141657a4d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x8e41fbe73f963a83;

    // 0x141657a50: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x1b;
    *(uint8_t*)0x7fff001fedfe = 0x22;
    *(uint8_t*)0x7fff001fedfd = 0x4b;
    *(uint8_t*)0x7fff001fedfc = 0xfe;
    *(uint8_t*)0x7fff001fedfb = 0xd5;
    *(uint8_t*)0x7fff001fedfa = 0x4a;
    *(uint8_t*)0x7fff001fedf9 = 0x6a;
    *(uint64_t*)0x7fff001fedf8 = v2811;

    // 0x141657a58: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2989;

    // 0x141657a76: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3014;

    // 0x141657a9a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3060;

    // 0x141657aa5: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t311;
    *(uint8_t*)0x7fff001fece6 = t312;
    *(uint8_t*)0x7fff001fece5 = t313;
    *(uint8_t*)0x7fff001fece4 = t314;
    *(uint8_t*)0x7fff001fece3 = t315;
    *(uint8_t*)0x7fff001fece2 = t316;
    *(uint8_t*)0x7fff001fece1 = t317;
    *(uint64_t*)0x7fff001fece0 = v3082;

    // 0x141657ab0: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x1b;
    *(uint8_t*)0x7fff001fed26 = 0xe2;
    *(uint8_t*)0x7fff001fed25 = 0x1;
    *(uint8_t*)0x7fff001fed24 = 0x22;
    *(uint8_t*)0x7fff001fed23 = 0xd0;
    *(uint8_t*)0x7fff001fed22 = 0x31;
    *(uint8_t*)0x7fff001fed21 = 0x30;
    *(uint64_t*)0x7fff001fed20 = v3101;

    // 0x141657abc: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3114;

    // 0x141657ac8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t318;
    *(uint8_t*)0x7fff001fedbe = t319;
    *(uint8_t*)0x7fff001fedbd = t320;
    *(uint8_t*)0x7fff001fedbc = t321;
    *(uint8_t*)0x7fff001fedbb = t322;
    *(uint8_t*)0x7fff001fedba = t323;
    *(uint8_t*)0x7fff001fedb9 = t324;
    *(uint64_t*)0x7fff001fedb8 = v3127;

    // 0x141657ad4: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t325;
    *(uint8_t*)0x7fff001fecee = t326;
    *(uint8_t*)0x7fff001feced = t327;
    *(uint8_t*)0x7fff001fecec = t328;
    *(uint8_t*)0x7fff001feceb = t329;
    *(uint8_t*)0x7fff001fecea = t330;
    *(uint8_t*)0x7fff001fece9 = t331;
    *(uint64_t*)0x7fff001fece8 = v3140;

    // 0x141657ae3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3153;

    // 0x141657af2: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t332;
    *(uint8_t*)0x7fff001fecce = t333;
    *(uint8_t*)0x7fff001feccd = t334;
    *(uint8_t*)0x7fff001feccc = t335;
    *(uint8_t*)0x7fff001feccb = t336;
    *(uint8_t*)0x7fff001fecca = t337;
    *(uint8_t*)0x7fff001fecc9 = t338;
    *(uint64_t*)0x7fff001fecc8 = v3166;

    // 0x141657b09: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t339;
    *(uint8_t*)0x7fff001fecbe = t340;
    *(uint8_t*)0x7fff001fecbd = t341;
    *(uint8_t*)0x7fff001fecbc = t342;
    *(uint8_t*)0x7fff001fecbb = t343;
    *(uint8_t*)0x7fff001fecba = t344;
    *(uint8_t*)0x7fff001fecb9 = t345;
    *(uint64_t*)0x7fff001fecb8 = v3181;

    // 0x141657b18: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t346;
    *(uint8_t*)0x7fff001fed2e = t347;
    *(uint8_t*)0x7fff001fed2d = t348;
    *(uint8_t*)0x7fff001fed2c = t349;
    *(uint8_t*)0x7fff001fed2b = t350;
    *(uint8_t*)0x7fff001fed2a = t351;
    *(uint8_t*)0x7fff001fed29 = t352;
    *(uint64_t*)0x7fff001fed28 = v3194;

    // 0x141657b27: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3207;

    // 0x141657b36: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3220;

    // 0x141657b45: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t353;
    *(uint8_t*)0x7fff001fec86 = t354;
    *(uint8_t*)0x7fff001fec85 = t355;
    *(uint8_t*)0x7fff001fec84 = t356;
    *(uint8_t*)0x7fff001fec83 = t357;
    *(uint8_t*)0x7fff001fec82 = t358;
    *(uint8_t*)0x7fff001fec81 = t359;
    *(uint64_t*)0x7fff001fec80 = v3233;

    // 0x141657bbc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141657bc3: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3383;

    // 0x141657bd0: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x141657c08: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3348;

    // 0x141657c1a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141657c21: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3502;

    // 0x141657c2e: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x1;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x141657c74: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141657c7b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3615;

    // 0x141657c87: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x141657cab: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3179;

    // 0x141657cc0: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3252;

    // 0x141657ce5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t360;
    *(uint8_t*)0x7fff001fed76 = t361;
    *(uint8_t*)0x7fff001fed75 = t362;
    *(uint8_t*)0x7fff001fed74 = t363;
    *(uint8_t*)0x7fff001fed73 = t364;
    *(uint8_t*)0x7fff001fed72 = t365;
    *(uint8_t*)0x7fff001fed71 = t366;
    *(uint64_t*)0x7fff001fed70 = v3728;

    // 0x141657d3f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3835;

    // 0x141657d58: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3861;

    // 0x141657d62: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3888;

    // 0x141657d6b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3907;

    // 0x141657d76: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3922;

    // 0x141657d86: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3827;

    // 0x141657d8a: sub r11d, esi
    *(bytes<0>*)<sym> = t367;

    // 0x141657d8d: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141657da2: lea ecx, [r10 + rsi]
    *(bytes<0>*)<sym> = t368;

    // 0x141657da6: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t369;
    *(uint8_t*)0x7fff001fee12 = t370;
    *(uint8_t*)0x7fff001fee11 = t371;
    *(uint32_t*)0x7fff001fee10 = v4001;

    // 0x141657dab: and eax, r12d
    *(bytes<0>*)<sym> = t372;

    // 0x141657dae: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t373;
    *(uint8_t*)0x7fff001fed6a = t374;
    *(uint8_t*)0x7fff001fed69 = t375;
    *(uint32_t*)0x7fff001fed68 = v4013;

    // 0x141657db6: sub eax, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x141657db9: add eax, 0x5d06
    *(bytes<0>*)<sym> = t377;

    // 0x141657dbe: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t378;
    *(uint8_t*)0x7fff001fed66 = t379;
    *(uint8_t*)0x7fff001fed65 = t380;
    *(uint8_t*)0x7fff001fed64 = t381;
    *(uint8_t*)0x7fff001fed63 = t382;
    *(uint8_t*)0x7fff001fed62 = t383;
    *(uint8_t*)0x7fff001fed61 = t384;
    *(uint64_t*)0x7fff001fed60 = v4040;

    // 0x141657dee: and r9d, r12d
    *(bytes<0>*)<sym> = t385;

    // 0x141657df3: cmp edx, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x141657dfc: test edx, edx
    *(bytes<0>*)<sym> = 0x1ffffffe;

    // 0x141657e01: add r15d, edi
    *(bytes<0>*)<sym> = t387;

    // 0x141657e0a: sub edx, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x141657e0e: and esi, r12d
    *(bytes<0>*)<sym> = t389;

    // 0x141657e1a: cmp eax, esi
    *(bytes<0>*)<sym> = t390;

    // 0x141657e1f: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t391;

    // 0x141657e33: add r11d, 0xfffc
    *(bytes<0>*)<sym> = t392;

    // 0x141657e3a: and r11d, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x141657e3d: cmp r11d, r9d
    *(bytes<0>*)<sym> = t394;

    // 0x141657e42: adc ebx, 0
    *(bytes<0>*)<sym> = t395;

    // 0x141657e45: and ebx, r12d
    *(bytes<0>*)<sym> = t396;

    // 0x141657e48: test eax, eax
    *(bytes<0>*)<sym> = 0x1fffffff;

    // 0x141657e59: cmp ebx, esi
    *(bytes<0>*)<sym> = t397;

    // 0x141657e5b: mov r11d, edi
    *(bytes<0>*)<sym> = t398;

    // 0x141657e8e: cmp dword ptr [rbp - 0x44], esi
    *(bytes<0>*)<sym> = t399;

    // 0x141657e95: add ecx, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x141657e9b: and r10d, r12d
    *(bytes<0>*)<sym> = t401;

    // 0x141657e9e: cmp r13d, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x141657ea4: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t401;

    // 0x141657eca: movzx eax, dil
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x141657fbd: mov ecx, r15d
    *(bytes<0>*)<sym> = t405;

    // 0x141657fd6: movzx eax, r15b
    *(bytes<0>*)<sym> = t406;

    // 0x141657fe1: imul edx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x141657feb: add ecx, edx
    *(bytes<0>*)<sym> = t408;

    // 0x141657fed: add ecx, 0xffffa2fa
    *(bytes<0>*)<sym> = t409;

    // 0x141657ffb: mov word ptr [rsi + rdx], cx
    *(uint8_t*)0x7fff001fed11 = t410;
    *(uint16_t*)0x7fff001fed10 = t411;

    // 0x141658003: lea edx, [rcx + r14]
    *(bytes<0>*)<sym> = t412;

    // 0x141658007: add edx, 4
    *(bytes<0>*)<sym> = t413;

    // 0x141658040: imul edx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x141658046: shr esi, 0xb
    *(bytes<0>*)<sym> = t415;

    // 0x141658049: add esi, 0x7e1
    *(bytes<0>*)<sym> = t416;

    // 0x14165804f: imul esi, eax
    *(bytes<0>*)<sym> = t417;

    // 0x141658054: lea eax, [rdx + 0x7fe]
    *(bytes<0>*)<sym> = t418;

    // 0x14165805a: add edx, 0x7fc
    *(bytes<0>*)<sym> = t419;

    // 0x141658065: and edx, esi
    *(bytes<0>*)<sym> = t420;

    // 0x141658067: and eax, esi
    *(bytes<0>*)<sym> = t421;

    // 0x141658075: cmp dx, ax
    *(bytes<0>*)<sym> = t422;

    // 0x14165807c: add esi, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x14165807e: shl esi, 0xb
    *(bytes<0>*)<sym> = t424;

    // 0x141658081: add eax, esi
    *(bytes<0>*)<sym> = t425;

    // 0x141658083: add eax, 0xfffff800
    *(bytes<0>*)<sym> = t426;

    // 0x141658088: mov word ptr [rdi + rcx], ax
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint16_t*)0x7fff001fed10 = t428;

    // 0x1416580a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5087;

    // 0x1416580eb: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5162;

    // 0x14165810d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5194;

    // 0x14165811a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5216;

    // 0x1416581bf: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5411;

    // 0x1416581ca: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v5430;

    // 0x1416581dc: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5457;

    // 0x1416581ed: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14165822a: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5342;

    // 0x14165823e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141658248: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5581;

    // 0x14165828b: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141658296: mov dword ptr [rbp - 0x44], ebx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1416582c7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5735;

    // 0x1416582ec: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0x85;
    *(uint8_t*)0x7fff001fed6d = 0xf1;
    *(uint8_t*)0x7fff001fed6c = 0x4d;
    *(uint8_t*)0x7fff001fed6b = 0x54;
    *(uint8_t*)0x7fff001fed6a = 0xc1;
    *(uint8_t*)0x7fff001fed69 = 0x92;
    *(uint64_t*)0x7fff001fed68 = v5763;

    // 0x14165833c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x84;
    *(uint8_t*)0x7fff001fed76 = 0x24;
    *(uint8_t*)0x7fff001fed75 = 0xc9;
    *(uint8_t*)0x7fff001fed74 = 0x63;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0x97;
    *(uint8_t*)0x7fff001fed71 = 0xb8;
    *(uint64_t*)0x7fff001fed70 = v5831;

    // 0x14165834c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5852;

    // 0x141658353: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x84;
    *(uint8_t*)0x7fff001fecf6 = 0x24;
    *(uint8_t*)0x7fff001fecf5 = 0xc9;
    *(uint8_t*)0x7fff001fecf4 = 0x63;
    *(uint8_t*)0x7fff001fecf3 = 0x93;
    *(uint8_t*)0x7fff001fecf2 = 0x97;
    *(uint8_t*)0x7fff001fecf1 = 0xb8;
    *(uint64_t*)0x7fff001fecf0 = v5871;

    // 0x14165835d: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v5890;

    // 0x1416583dc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6021;

    // 0x14165842e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5695;

    // 0x141658443: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v6145;

    // 0x141658454: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v6176;

    // 0x141658468: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6205;

    // 0x1416584b8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6286;

    // 0x141658556: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x84;
    *(uint8_t*)0x7fff001fedae = 0xa8;
    *(uint8_t*)0x7fff001fedad = 0xe9;
    *(uint8_t*)0x7fff001fedac = 0x56;
    *(uint8_t*)0x7fff001fedab = 0x21;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0xb;
    *(uint64_t*)0x7fff001feda8 = v6466;

    // 0x1416585b9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x10;
    *(uint8_t*)0x7fff001fed01 = 0xe5;
    *(uint64_t*)0x7fff001fed00 = v6598;

    // 0x1416586c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6926;

    // 0x1416586d7: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6951;

    // 0x14165871e: cmp r12, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x141658729: and eax, r15d
    *(bytes<0>*)<sym> = t430;

    // 0x14165872c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v7055;

    // 0x14165879d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7185;

    // 0x1416587c2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7777d0c050dfbbba;

    // 0x141658800: mov qword ptr [r13 + rcx], r11
    *(uint64_t*)0x7fff001fed10 = v7287;

    // 0x14165881f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe8581599085a917e;

    // 0x14165886c: movups xmmword ptr [rcx + r11], xmm1
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint8_t*)0x7fff001fed18 = 0xff;
    *(uint128_t*)0x7fff001fed10 = 0xffffffffffffffff8424c9639397b84e;

    // 0x14165888d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6d3ed58555881daf;

    // 0x1416588a1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7458;

    // 0x1416588d4: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x26;
    *(uint8_t*)0x7fff001fed8e = 0xb4;
    *(uint8_t*)0x7fff001fed8d = 0xe7;
    *(uint8_t*)0x7fff001fed8c = 0xec;
    *(uint8_t*)0x7fff001fed8b = 0x67;
    *(uint8_t*)0x7fff001fed8a = 0x8d;
    *(uint8_t*)0x7fff001fed89 = 0xcd;
    *(uint64_t*)0x7fff001fed88 = v7529;

    // 0x141658924: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xfa;
    *(uint8_t*)0x7fff001fed7e = 0xca;
    *(uint8_t*)0x7fff001fed7d = 0x3;
    *(uint8_t*)0x7fff001fed7c = 0xb9;
    *(uint8_t*)0x7fff001fed7b = 0x39;
    *(uint8_t*)0x7fff001fed7a = 0x76;
    *(uint8_t*)0x7fff001fed79 = 0xcf;
    *(uint64_t*)0x7fff001fed78 = v7628;

    // 0x1416589a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7784;

    // 0x1416589be: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t438;
    *(uint8_t*)0x7fff001fee0e = t439;
    *(uint8_t*)0x7fff001fee0d = t440;
    *(uint8_t*)0x7fff001fee0c = t441;
    *(uint8_t*)0x7fff001fee0b = t442;
    *(uint8_t*)0x7fff001fee0a = t443;
    *(uint8_t*)0x7fff001fee09 = t444;
    *(uint64_t*)0x7fff001fee08 = v7817;

    // 0x1416589d2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7840;

    // 0x1416589e7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4e5fbd738b949883;

    // 0x141658a29: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001fed17 = 0x84;
    *(uint8_t*)0x7fff001fed16 = 0x7c;
    *(uint8_t*)0x7fff001fed15 = 0xc4;
    *(uint8_t*)0x7fff001fed14 = 0xdc;
    *(uint8_t*)0x7fff001fed13 = 0xab;
    *(uint8_t*)0x7fff001fed12 = 0xa8;
    *(uint8_t*)0x7fff001fed11 = 0xef;
    *(uint64_t*)0x7fff001fed10 = v7922;

    // 0x141658a44: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x128464eeef09170d;

    // 0x141658a4e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7972;

    // 0x141658a92: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v8031;

    // 0x141658ab6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1a9e961e02d81fee;

    // 0x141658ac0: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141658af3: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x78;
    *(uint8_t*)0x7fff001fee2e = 0x97;
    *(uint8_t*)0x7fff001fee2d = 0xd;
    *(uint8_t*)0x7fff001fee2c = 0x8c;
    *(uint8_t*)0x7fff001fee2b = 0x6a;
    *(uint8_t*)0x7fff001fee2a = 0x87;
    *(uint8_t*)0x7fff001fee29 = 0xfe;
    *(uint64_t*)0x7fff001fee28 = v8157;

    // 0x141658b40: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x65;
    *(uint8_t*)0x7fff001fed86 = 0xe4;
    *(uint8_t*)0x7fff001fed85 = 0x42;
    *(uint8_t*)0x7fff001fed84 = 0xa8;
    *(uint8_t*)0x7fff001fed83 = 0xba;
    *(uint8_t*)0x7fff001fed82 = 0x52;
    *(uint8_t*)0x7fff001fed81 = 0x63;
    *(uint64_t*)0x7fff001fed80 = v8260;

    // 0x141658ba8: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v8396;

    // 0x141658c70: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v8404;

    // 0x141658c73: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v8646;

    // 0x141658c9f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8374;

    // 0x141658d3c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8298;

    // 0x141658db1: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8712;

    // 0x141658f22: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t466;
    *(uint8_t*)0x7fff001fee96 = t467;
    *(uint8_t*)0x7fff001fee95 = t468;
    *(uint8_t*)0x7fff001fee94 = t469;
    *(uint8_t*)0x7fff001fee93 = t470;
    *(uint8_t*)0x7fff001fee92 = t471;
    *(uint8_t*)0x7fff001fee91 = t472;
    *(uint64_t*)0x7fff001fee90 = v8741;

    // 0x141658f48: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9465;

    // 0x141658f5f: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v8910;

    // 0x141658fd9: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9029;

    // 0x141659003: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t480;
    *(uint8_t*)0x7fff001fef96 = t481;
    *(uint8_t*)0x7fff001fef95 = t482;
    *(uint8_t*)0x7fff001fef94 = t483;
    *(uint8_t*)0x7fff001fef93 = t484;
    *(uint8_t*)0x7fff001fef92 = t485;
    *(uint8_t*)0x7fff001fef91 = t486;
    *(uint64_t*)0x7fff001fef90 = v9300;

    // 0x141659016: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t487;
    *(uint8_t*)0x7fff001fef9e = t488;
    *(uint8_t*)0x7fff001fef9d = t489;
    *(uint8_t*)0x7fff001fef9c = t490;
    *(uint8_t*)0x7fff001fef9b = t491;
    *(uint8_t*)0x7fff001fef9a = t492;
    *(uint8_t*)0x7fff001fef99 = t493;
    *(uint64_t*)0x7fff001fef98 = v9393;

    // 0x14165902c: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9760;

    // 0x141659034: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9752;

    // 0x14165907b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v9853;

    // 0x14165912b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x97;
    *(uint8_t*)0x7fff001fefde = 0x5f;
    *(uint8_t*)0x7fff001fefdd = 0x10;
    *(uint8_t*)0x7fff001fefdc = 0x9a;
    *(uint8_t*)0x7fff001fefdb = 0x41;
    *(uint8_t*)0x7fff001fefda = 0xd2;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v10042;

    // 0x14048a0dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14048a0e1;

    // 0x14048a0e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14048a0ed;

    // 0x14010e5bc: push rsi
    *(uint8_t*)0x7fff001feff7 = t501;
    *(uint8_t*)0x7fff001feff6 = t502;
    *(uint8_t*)0x7fff001feff5 = t503;
    *(uint8_t*)0x7fff001feff4 = t504;
    *(uint8_t*)0x7fff001feff3 = t505;
    *(uint8_t*)0x7fff001feff2 = t506;
    *(uint8_t*)0x7fff001feff1 = t507;
    *(uint64_t*)0x7fff001feff0 = v10265;

    // 0x14010e5bd: push rbx
    *(uint8_t*)0x7fff001fefef = t508;
    *(uint8_t*)0x7fff001fefee = t509;
    *(uint8_t*)0x7fff001fefed = t510;
    *(uint8_t*)0x7fff001fefec = t511;
    *(uint8_t*)0x7fff001fefeb = t512;
    *(uint8_t*)0x7fff001fefea = t513;
    *(uint8_t*)0x7fff001fefe9 = t514;
    *(uint64_t*)0x7fff001fefe8 = v10295;

    // 0x14010e633: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x10;
    *(uint8_t*)0x7fff001fefb9 = 0xe6;
    *(uint64_t*)0x7fff001fefb8 = 0x14010e635;

    // 0xcd0588c834c383b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xcd0588c834c383b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xcd0588c834c383b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xcd0588c834c383b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xcd0588c834c383ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xcd0588c834c383bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xcd0588c834c383be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xcd0588c834c383c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xcd0588c834c383c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xcd0588c834c383c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xcd0588c834c383c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xcd0588c834c383c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xcd0588c834c383ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xcd0588c834c383cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xcd0588c834c383ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xcd0588c834c383d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xcd0588c834c383d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xcd0588c834c383d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xcd0588c834c383d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xcd0588c834c383d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xcd0588c834c383da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xcd0588c834c383dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xcd0588c834c383de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xcd0588c834c383e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xcd0588c834c383e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xcd0588c834c383e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xcd0588c834c383e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xcd0588c834c383e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xcd0588c834c383ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xcd0588c834c383ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xcd0588c834c383ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xcd0588c834c383f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xcd0588c834c383f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xcd0588c834c383f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xcd0588c834c383f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xcd0588c834c383f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xcd0588c834c383fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xcd0588c834c383fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xcd0588c834c383fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xcd0588c834c38400: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xcd0588c834c38402: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;
```
