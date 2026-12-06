# Devirtualized pseudocode — chain driver_14045ef9c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045ef9c` |
| seed | `0xa83cbaff13f9e4da` |
| insns_emulated | `4000` |
| expected_insns | `2051` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3791f2b7b5842cbc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1946 |
| raw mem_writes | 5362 |
| stmts after lifting | 3662 |
| constant-only writes before fold | 2114 |
| constant-only writes after fold  | 2114 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 1327 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.64 |

## Final register state (meta.final_regs)

```
   rax = 0xb99c340c61646c04
   rcx = 0x393a9f2985a813ca
   rdx = 0x3791f2b7b5841e34
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3791f2b7b5842cbe
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3016)
    t2 = (v4018 - v3827)
    t3 = (v4039 - v4016)
    t4 = (v4194 + v4022)
    t5 = (v4053 + v4049)
    t6 = (v4247 + v4202)
    t7 = (v4586 + v4022)
    t8 = (v4632 - v4625)
    t9 = (v4682 + v4634)
   t10 = (v4625 + v4590)
   t11 = (v4950 + v4942)
   t12 = (v4952 + v4960)
   t13 = (v5418 ^ v5414)
   t14 = (v5420 * v5414)
   t15 = (v5431 >> 0x3c)
   t16 = (v5440 >> 0x20)
   t17 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t18 = (v5449 ^ v5427)
   t19 = (v5468 * v5414)
   t20 = (v5481 ^ v5479)
   t21 = (v5485 * v5479)
   t22 = (v5496 >> 0x3c)
   t23 = (v5505 >> 0x20)
   t24 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
   t25 = (v5514 ^ v5492)
   t26 = (v5521 * v5479)
   t27 = (v5528 ^ v5475)
   t28 = (v5416 ^ v5539)
   t29 = (v5541 * v5539)
   t30 = (v5552 >> 0x3c)
   t31 = (v5561 >> 0x20)
   t32 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t33 = (v5577 ^ v5532)
   t34 = (v5570 ^ v5548)
   t35 = (v5586 * v5539)
   t36 = (v5593 ^ v5475)
   t37 = (v5606 ^ v5604)
   t38 = (v5608 * v5604)
   t39 = (v5619 >> 0x3c)
   t40 = (v5628 >> 0x20)
   t41 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t42 = (v5644 ^ v5597)
   t43 = (v5646 | v5579)
   t44 = (v5637 ^ v5615)
   t45 = (v5660 * v5604)
   t46 = (v5667 ^ v5475)
   t47 = (v5678 ^ v5671)
   t48 = (v5680 | v5653)
   t49 = concat(extract<63:8>(v5693), ((v5698 == 1) ? 0x1 : 0x0))
   t50 = (v5900 + v4022)
   t51 = (v5916 + v4202)
   t52 = concat(extract<63:8>(v5693), (((v5698 == 1) ? 0x1 : 0x0) - extract<7:0>(v5930)))
   t53 = concat(extract<63:16>(v5693), 0x0)
   t54 = concat(extract<63:8>(v5942), extract<7:0>(v5930))
   t55 = (v6358 + v6326)
   t56 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v6067)
   t57 = (v6503 - v6501)
   t58 = (v6505 + v6345)
   t59 = (v6523 + v6521)
   t60 = (v6525 + v6533)
   t61 = zext<?>(v6675)
   t62 = zext<?>(v6923)
   t63 = (v8874 - v8070)
   t64 = (v9328 * v2805)
   t65 = (v9330 - v9278)
   t66 = zext<?>(v9389)
   t67 = zext<?>(v9392)
   t68 = zext<?>(v9400)
   t69 = zext<?>(v9409)
   t70 = zext<?>(v9414)
   t71 = zext<?>(v9422)
   t72 = zext<?>(v9431)
   t73 = zext<?>(v9434)
   t74 = zext<?>(v9443)
   t75 = (v9451 >> 0x1d)
   t76 = (v9460 >> 0x1c)
   t77 = zext<?>(v9469)
   t78 = concat(0x0, ((v9486 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v9511)
   t81 = zext<?>(v9522)
   t82 = zext<?>(v9527)
   t83 = zext<?>(v9536)
   t84 = (v9537 << 0x1d)
   t85 = (v9444 | v9547)
   t86 = zext<?>(v9563)
   t87 = zext<?>(v9571)
   t88 = (v9581 >> 0x3a)
   t89 = (v9590 >> 0x39)
   t90 = concat(extract<63:8>(v9592), (extract<7:0>(v9592) & 0x34))
   t91 = concat(0x9e81f, ((v9608 == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v9512), ((v9621 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v9486 == 1) ? 0x1 : 0x0) & ((v9621 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, ((((v9486 == 1) ? 0x1 : 0x0) & ((v9621 == 1) ? 0x1 : 0x0)) | ((v9608 == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v9572), (((~(v9641) & ~(v9645)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v9660)
   t97 = zext<?>(v9668)
   t98 = concat(extract<63:8>(v9669), ((v9682 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9641) & ~(v9645)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9641) & ~(v9645)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9592) & 0x34)))
  t102 = concat(0x0, (((((v9486 == 1) ? 0x1 : 0x0) & ((v9621 == 1) ? 0x1 : 0x0)) | ((v9608 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583)))
  t103 = concat(0x0, ((((((v9486 == 1) ? 0x1 : 0x0) & ((v9621 == 1) ? 0x1 : 0x0)) | ((v9608 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583)) - ((((((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9641) & ~(v9645)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9592) & 0x34))))
  t104 = concat(0x0, (((((((v9486 == 1) ? 0x1 : 0x0) & ((v9621 == 1) ? 0x1 : 0x0)) | ((v9608 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583)) - ((((((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9641) & ~(v9645)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9592) & 0x34))) + 0x3a))
  t105 = zext<?>(v9732)
  t106 = (v9733 << 0x3a)
  t107 = (v9554 & v9303)
  t108 = (v9742 | v9735)
  t109 = (v9785 - v9749)
  t110 = (v9749 + v9795)
  t111 = zext<?>(v9813)
  t112 = zext<?>(v9816)
  t113 = zext<?>(v9824)
  t114 = zext<?>(v9835)
  t115 = zext<?>(v9843)
  t116 = zext<?>(v9852)
  t117 = zext<?>(v9861)
  t118 = zext<?>(v9870)
  t119 = concat(0x0, ((v9887 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v9921)
  t122 = zext<?>(v9924)
  t123 = (v9933 << 0x1d)
  t124 = (v9871 | v9935)
  t125 = zext<?>(v9949)
  t126 = zext<?>(v9952)
  t127 = zext<?>(v9960)
  t128 = zext<?>(v9963)
  t129 = concat(0x0, ((v9970 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((v9887 == 1) ? 0x1 : 0x0) & ((v9970 == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v9925), (((~(v9983) & ~(v9987)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v9991)
  t133 = concat(extract<63:8>(v9992), ((v9998 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, ((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v9998 == 1) ? 0x1 : 0x0)))
  t135 = concat(0x0, (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v9998 == 1) ? 0x1 : 0x0)) | (((~(v9983) & ~(v9987)) == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, ((((v9887 == 1) ? 0x1 : 0x0) & ((v9970 == 1) ? 0x1 : 0x0)) - (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v9998 == 1) ? 0x1 : 0x0)) | (((~(v9983) & ~(v9987)) == 1) ? 0x1 : 0x0))))
  t137 = zext<?>(v10025)
  t138 = (v10026 << 0x3a)
  t139 = (v9942 & v10035)
  t140 = (v10037 - v9801)
  t141 = (v10044 + v10028)
  t142 = (v10060 - v9795)
  t143 = (v10270 * v9387)
  t144 = -(v9387)
  t145 = (v10421 * v10423)
  t146 = (v10480 * v10478)
  t147 = (v10482 + v10425)
  t148 = (v10474 * v10419)
  t149 = (v10498 * v10423)
  t150 = (v9811 >> 0x3e)
  t151 = (v10500 + v10494)
  t152 = (v10528 + v10521)
  t153 = (v10544 * v10478)
  t154 = (v10546 + v10494)
  t155 = concat(extract<63:8>(v10423), 0x0)
  t156 = concat(extract<63:8>(v10423), 0x1)
  t157 = (v11035 * v11037)
  t158 = (v11051 * v11049)
  t159 = (v11053 + v11039)
  t160 = (v11191 * v11037)
  t161 = (v11185 + v11193)
  t162 = (v11045 * v11033)
  t163 = (v11209 + v11197)
  t164 = (v11219 * v11189)
  t165 = (v11211 + v11205)
  t166 = (v11221 + v11205)
  t167 = (v11380 >> 0x3a)
  t168 = (v11391 >> 0x3a)
  t169 = (v11411 >> 0x1d)
  t170 = (v11420 >> 0x1d)
  t171 = zext<?>(v11429)
  t172 = zext<?>(v11432)
  t173 = zext<?>(v11443)
  t174 = zext<?>(v11451)
  t175 = zext<?>(v11462)
  t176 = concat(0x0, (((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v11516 == 0) ? 0x1 : 0x0))
  t178 = zext<?>(v11520)
  t179 = zext<?>(v11523)
  t180 = zext<?>(v11526)
  t181 = zext<?>(v11535)
  t182 = zext<?>(v11546)
  t183 = zext<?>(v11554)
  t184 = zext<?>(v11565)
  t185 = concat(extract<63:8>(v11566), (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v11583)
  t187 = concat(extract<63:8>(v11584), ((v11591 == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)))
  t189 = concat(0x0, (((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v11547), ((v11614 == 0) ? 0x1 : 0x0))
  t191 = concat(extract<63:8>(v11584), ((v11614 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x0, ((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634)))
  t195 = concat(0x0, ((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)))
  t196 = concat(0x0, (((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)) - (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634))))
  t197 = zext<?>(v11662)
  t198 = zext<?>(v11673)
  t199 = concat(0x0, ((v11690 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v11698)
  t201 = concat(extract<63:8>(v11699), ((v11706 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v11710)
  t203 = concat(extract<63:8>(v11711), (((v11690 == 1) ? 0x1 : 0x0) & ((v11706 == 1) ? 0x1 : 0x0)))
  t204 = zext<?>(v11720)
  t205 = zext<?>(v11723)
  t206 = zext<?>(v11732)
  t207 = concat(0x0, ((v11742 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((v11742 == 1) ? 0x1 : 0x0) | (((v11690 == 1) ? 0x1 : 0x0) & ((v11706 == 1) ? 0x1 : 0x0))))
  t209 = concat(0x0, ((((v11742 == 1) ? 0x1 : 0x0) | (((v11690 == 1) ? 0x1 : 0x0) & ((v11706 == 1) ? 0x1 : 0x0))) + (((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)) - (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634)))))
  t210 = concat(0x0, (((((v11742 == 1) ? 0x1 : 0x0) | (((v11690 == 1) ? 0x1 : 0x0) & ((v11706 == 1) ? 0x1 : 0x0))) + (((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)) - (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634)))) & 0x20))
  t211 = concat(0x0, ((((((v11742 == 1) ? 0x1 : 0x0) | (((v11690 == 1) ? 0x1 : 0x0) & ((v11706 == 1) ? 0x1 : 0x0))) + (((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)) - (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634)))) & 0x20) >> 0x5))
  t212 = zext<?>(v11781)
  t213 = zext<?>(v11790)
  t214 = zext<?>(v11801)
  t215 = zext<?>(v11809)
  t216 = concat(0x0, (((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v11836)
  t218 = concat(extract<63:8>(v11802), ((v11850 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, ((v11873 == 0) ? 0x1 : 0x0))
  t221 = zext<?>(v11877)
  t222 = zext<?>(v11886)
  t223 = zext<?>(v11895)
  t224 = zext<?>(v11903)
  t225 = zext<?>(v11912)
  t226 = zext<?>(v11921)
  t227 = concat(extract<63:8>(v11896), (((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v11896), ((((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0) | ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0))))
  t229 = concat(0x0, ((v11951 == 0) ? 0x1 : 0x0))
  t230 = concat(extract<63:8>(v11922), ((v11951 == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, (((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)) | ((v11951 == 0) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)) | ((v11951 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11382)))
  t234 = (v11555 << 0x1d)
  t235 = (v11463 | v11979)
  t236 = (v11986 & v11993)
  t237 = zext<?>(v12003)
  t238 = (v12004 << 0x3a)
  t239 = (v11995 | v12006)
  t240 = (v12022 ^ v12020)
  t241 = (v12024 * v12020)
  t242 = (v12035 >> 0x3c)
  t243 = (v12044 >> 0x20)
  t244 = (v12046 >> (zext<64>(extract<7:0>(v12037)) & 0x3f))
  t245 = concat(extract<63:8>(v11896), (((((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0) | ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11634)))
  t246 = concat(extract<63:8>(v11896), ((((((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0) | ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11634)) - (((((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)) | ((v11951 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11382))))
  t247 = (v12053 ^ v12031)
  t248 = (v12076 * v12020)
  t249 = (v12089 ^ v12087)
  t250 = (v12091 * v12087)
  t251 = (v12102 >> 0x3c)
  t252 = (v12111 >> 0x20)
  t253 = (v12113 >> (zext<64>(extract<7:0>(v12104)) & 0x3f))
  t254 = (v12120 ^ v12098)
  t255 = (v12127 * v12087)
  t256 = (v12083 ^ v12134)
  t257 = (v12147 ^ v12145)
  t258 = (v12149 * v12145)
  t259 = (v12160 >> 0x3c)
  t260 = (v12169 >> 0x20)
  t261 = (v12171 >> (zext<64>(extract<7:0>(v12162)) & 0x3f))
  t262 = (v12185 ^ v12138)
  t263 = (v12178 ^ v12156)
  t264 = (v12194 * v12145)
  t265 = (v12201 ^ v12134)
  t266 = (v12013 ^ v12212)
  t267 = (v12214 * v12212)
  t268 = (v12225 >> 0x3c)
  t269 = (v12234 >> 0x20)
  t270 = (v12236 >> (zext<64>(extract<7:0>(v12227)) & 0x3f))
  t271 = (v12250 ^ v12205)
  t272 = (v12252 | v12187)
  t273 = (v12243 ^ v12221)
  t274 = (v12266 * v12212)
  t275 = (v12273 ^ v12134)
  t276 = (v12284 ^ v12277)
  t277 = concat(extract<63:8>(v11896), (((((((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0) | ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11634)) - (((((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)) | ((v11951 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11382))) & 0x20))
  t278 = concat(extract<63:8>(v11896), ((((((((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0) | ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11634)) - (((((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)) | ((v11951 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11382))) & 0x20) >> 0x5))
  t279 = zext<?>(v12307)
  t280 = concat(extract<63:8>(v12308), (((((((v11742 == 1) ? 0x1 : 0x0) | (((v11690 == 1) ? 0x1 : 0x0) & ((v11706 == 1) ? 0x1 : 0x0))) + (((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)) - (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634)))) & 0x20) >> 0x5) & ((((((((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0) | ((((~(v11826) & ~(v11830)) == 1) ? 0x1 : 0x0) & ((v11850 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11634)) - (((((v11873 == 0) ? 0x1 : 0x0) & ((v11951 == 1) ? 0x1 : 0x0)) | ((v11951 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11382))) & 0x20) >> 0x5)))
  t281 = (v12286 | v12259)
  t282 = concat(extract<63:8>(v12324), ((v12329 == 0) ? 0x1 : 0x0))
  t283 = (v12437 & 0xffffffffffffff00)
  t284 = zext<?>(v12488)
  t285 = (v12479 + v12489)
  t286 = (v12567 ^ v12594)
  t287 = (v12603 - v12596)
  t288 = (v12629 - v12621)
  t289 = (v12586 + v12631)
  t290 = (v12712 - v12621)
  t291 = (v12722 + v12697)
  t292 = (v12760 + v12752)
  t293 = (v12902 * v12882)
  t294 = (v13383 * v13381)
  t295 = (v13389 >> 0x20)
  t296 = (v13398 >> 0x3c)
  t297 = (v13391 >> (zext<64>(extract<7:0>(v13400)) & 0x3f))
  t298 = (v13407 ^ v13385)
  t299 = (v13414 * v13381)
  t300 = (v13421 ^ v13325)
  t301 = concat(0x0, vip_ctx_208)
  t302 = (v13436 * v13425)
  t303 = (v13442 ^ v13325)
  t304 = (v13444 ^ v13438)
  t305 = (v13458 * v13425)
  t306 = (v13464 - v13460)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2050)
  t315 = extract<55:48>(v2050)
  t316 = extract<47:40>(v2050)
  t317 = extract<39:32>(v2050)
  t318 = extract<31:24>(v2050)
  t319 = extract<23:16>(v2050)
  t320 = extract<15:8>(v2050)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2057)
  t364 = extract<55:48>(v2057)
  t365 = extract<47:40>(v2057)
  t366 = extract<39:32>(v2057)
  t367 = extract<31:24>(v2057)
  t368 = extract<23:16>(v2057)
  t369 = extract<15:8>(v2057)
  t370 = extract<63:56>(v2403)
  t371 = extract<55:48>(v2403)
  t372 = extract<47:40>(v2403)
  t373 = extract<39:32>(v2403)
  t374 = extract<31:24>(v2403)
  t375 = extract<23:16>(v2403)
  t376 = extract<15:8>(v2403)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2049)
  t385 = extract<55:48>(v2049)
  t386 = extract<47:40>(v2049)
  t387 = extract<39:32>(v2049)
  t388 = extract<31:24>(v2049)
  t389 = extract<23:16>(v2049)
  t390 = extract<15:8>(v2049)
  t391 = extract<63:56>(v2805)
  t392 = extract<55:48>(v2805)
  t393 = extract<47:40>(v2805)
  t394 = extract<39:32>(v2805)
  t395 = extract<31:24>(v2805)
  t396 = extract<23:16>(v2805)
  t397 = extract<15:8>(v2805)
  t398 = extract<63:56>(v2818)
  t399 = extract<55:48>(v2818)
  t400 = extract<47:40>(v2818)
  t401 = extract<39:32>(v2818)
  t402 = extract<31:24>(v2818)
  t403 = extract<23:16>(v2818)
  t404 = extract<15:8>(v2818)
  t405 = extract<63:56>(v2844)
  t406 = extract<55:48>(v2844)
  t407 = extract<47:40>(v2844)
  t408 = extract<39:32>(v2844)
  t409 = extract<31:24>(v2844)
  t410 = extract<23:16>(v2844)
  t411 = extract<15:8>(v2844)
  t412 = extract<63:56>(v2964)
  t413 = extract<55:48>(v2964)
  t414 = extract<47:40>(v2964)
  t415 = extract<39:32>(v2964)
  t416 = extract<31:24>(v2964)
  t417 = extract<23:16>(v2964)
  t418 = extract<15:8>(v2964)
  t419 = extract<63:56>(v2990)
  t420 = extract<55:48>(v2990)
  t421 = extract<47:40>(v2990)
  t422 = extract<39:32>(v2990)
  t423 = extract<31:24>(v2990)
  t424 = extract<23:16>(v2990)
  t425 = extract<15:8>(v2990)
  t426 = extract<63:56>(v3003)
  t427 = extract<55:48>(v3003)
  t428 = extract<47:40>(v3003)
  t429 = extract<39:32>(v3003)
  t430 = extract<31:24>(v3003)
  t431 = extract<23:16>(v3003)
  t432 = extract<15:8>(v3003)
  t433 = zext<?>(v2531)
  t434 = extract<63:56>(v3017)
  t435 = extract<55:48>(v3017)
  t436 = extract<47:40>(v3017)
  t437 = extract<39:32>(v3017)
  t438 = extract<31:24>(v3016)
  t439 = extract<23:16>(v3016)
  t440 = extract<15:8>(v3016)
  t441 = extract<63:56>(v3030)
  t442 = extract<55:48>(v3030)
  t443 = extract<47:40>(v3030)
  t444 = extract<39:32>(v3030)
  t445 = extract<31:24>(v3030)
  t446 = extract<23:16>(v3030)
  t447 = extract<15:8>(v3030)
  t448 = extract<63:56>(v3043)
  t449 = extract<55:48>(v3043)
  t450 = extract<47:40>(v3043)
  t451 = extract<39:32>(v3043)
  t452 = extract<31:24>(v3043)
  t453 = extract<23:16>(v3043)
  t454 = extract<15:8>(v3043)
  t455 = extract<63:56>(v3056)
  t456 = extract<55:48>(v3056)
  t457 = extract<47:40>(v3056)
  t458 = extract<39:32>(v3056)
  t459 = extract<31:24>(v3056)
  t460 = extract<23:16>(v3056)
  t461 = extract<15:8>(v3056)
  t462 = extract<63:56>(v4202)
  t463 = extract<55:48>(v4202)
  t464 = extract<47:40>(v4202)
  t465 = extract<39:32>(v4202)
  t466 = extract<31:24>(v4202)
  t467 = extract<23:16>(v4202)
  t468 = extract<15:8>(v4202)
  t469 = extract<63:56>(v4228)
  t470 = extract<55:48>(v4228)
  t471 = extract<47:40>(v4228)
  t472 = extract<39:32>(v4228)
  t473 = extract<31:24>(v4228)
  t474 = extract<23:16>(v4228)
  t475 = extract<15:8>(v4228)
  t476 = extract<63:56>(v4049)
  t477 = extract<55:48>(v4049)
  t478 = extract<47:40>(v4049)
  t479 = extract<39:32>(v4049)
  t480 = extract<31:24>(v4049)
  t481 = extract<23:16>(v4049)
  t482 = extract<15:8>(v4049)
  t483 = extract<63:56>(v4022)
  t484 = extract<55:48>(v4022)
  t485 = extract<47:40>(v4022)
  t486 = extract<39:32>(v4022)
  t487 = extract<31:24>(v4022)
  t488 = extract<23:16>(v4022)
  t489 = extract<15:8>(v4022)
  t490 = concat(v6474, v6475)
  t491 = zext<?>(v6674)
  t492 = extract<63:56>(v6676)
  t493 = extract<55:48>(v6676)
  t494 = extract<47:40>(v6676)
  t495 = extract<39:32>(v6676)
  t496 = extract<31:24>(v6675)
  t497 = extract<23:16>(v6675)
  t498 = (v6675 >> 0x3)
  t499 = extract<63:56>(v6924)
  t500 = extract<55:48>(v6924)
  t501 = extract<47:40>(v6924)
  t502 = extract<39:32>(v6924)
  t503 = extract<31:24>(v6923)
  t504 = extract<23:16>(v6923)
  t505 = extract<15:8>(v6923)
  t506 = extract<31:0>(v9387)
  t507 = (v9389 & 0xc1b624f)
  t508 = (v9392 + v9392)
  t509 = extract<31:0>((v9387 + v9385))
  t510 = (v9409 & 0x1fffffff)
  t511 = -(v9400)
  t512 = extract<31:0>((v9387 + v9423))
  t513 = (v9431 + 0xc1b624f)
  t514 = (v9434 & 0x1fffffff)
  t515 = (extract<31:0>(v9462) & 0x13d03fd0)
  t516 = (v9414 - 0xc1b624f)
  t517 = (v9443 - v9414)
  t518 = (extract<31:0>(v9453) + extract<31:0>(v9492))
  t519 = extract<31:0>((v9512 + v9520))
  t520 = (v9522 - v9469)
  t521 = (v9527 - extract<31:0>(v9509))
  t522 = (v9522 & 0x1fffffff)
  t523 = (v9536 & 0x1fffffff)
  t524 = (v9563 - 0x9e81fe8)
  t525 = (v9511 & 0x1fffffff)
  t526 = (v9571 - v9563)
  t527 = (v9469 | extract<31:0>(v9509))
  t528 = -(v9660)
  t529 = (v9668 & 0x1fffffff)
  t530 = (((((((v9486 == 1) ? 0x1 : 0x0) & ((v9621 == 1) ? 0x1 : 0x0)) | ((v9608 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583)) - ((((((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0) & ((v9682 == 1) ? 0x1 : 0x0)) | (((~(v9641) & ~(v9645)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9592) & 0x34))) + 0x3a)
  t531 = zext<?>(v9731)
  t532 = extract<31:0>(v9811)
  t533 = (v9813 | 0xfffffff)
  t534 = (0xfffffff + extract<31:0>(v9811))
  t535 = (v9824 & 0x1fffffff)
  t536 = -(v9816)
  t537 = (v9843 + extract<31:0>(v9811))
  t538 = (v9852 + 0xfffffff)
  t539 = (v9861 & 0x1fffffff)
  t540 = (v9835 - 0xfffffff)
  t541 = (v9870 - v9835)
  t542 = extract<31:0>(v9893)
  t543 = (v9921 - extract<31:0>(v9910))
  t544 = (v9949 >> 0x1d)
  t545 = (v9960 + v9952)
  t546 = (v9924 - v9963)
  t547 = (v9952 + extract<31:0>(v9910))
  t548 = ((((v9887 == 1) ? 0x1 : 0x0) & ((v9970 == 1) ? 0x1 : 0x0)) - (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v9998 == 1) ? 0x1 : 0x0)) | (((~(v9983) & ~(v9987)) == 1) ? 0x1 : 0x0)))
  t549 = zext<?>(v10024)
  t550 = extract<63:56>(v10098)
  t551 = extract<55:48>(v10098)
  t552 = extract<47:40>(v10098)
  t553 = extract<39:32>(v10098)
  t554 = extract<31:24>(v10098)
  t555 = extract<23:16>(v10098)
  t556 = extract<15:8>(v10098)
  t557 = extract<63:56>(v10391)
  t558 = extract<55:48>(v10391)
  t559 = extract<47:40>(v10391)
  t560 = extract<39:32>(v10391)
  t561 = extract<31:24>(v10391)
  t562 = extract<23:16>(v10391)
  t563 = extract<15:8>(v10391)
  t564 = extract<63:56>(v10582)
  t565 = extract<55:48>(v10582)
  t566 = extract<47:40>(v10582)
  t567 = extract<39:32>(v10582)
  t568 = extract<31:24>(v10582)
  t569 = extract<23:16>(v10582)
  t570 = extract<15:8>(v10582)
  t571 = extract<63:56>(v11272)
  t572 = extract<55:48>(v11272)
  t573 = extract<47:40>(v11272)
  t574 = extract<39:32>(v11272)
  t575 = extract<31:24>(v11272)
  t576 = extract<23:16>(v11272)
  t577 = extract<15:8>(v11272)
  t578 = extract<63:56>(v11393)
  t579 = extract<55:48>(v11393)
  t580 = extract<47:40>(v11393)
  t581 = extract<39:32>(v11393)
  t582 = extract<31:24>(v11393)
  t583 = extract<23:16>(v11393)
  t584 = extract<15:8>(v11393)
  t585 = extract<31:0>(v11389)
  t586 = -(v11429)
  t587 = (v11432 & 0x1fffffff)
  t588 = (extract<31:0>(v11378) - extract<31:0>(v11389))
  t589 = (v11451 & 0x1fffffff)
  t590 = (v11443 - v11462)
  t591 = extract<31:0>((v11422 + v11518))
  t592 = extract<31:0>(v11413)
  t593 = (v11523 - v11520)
  t594 = -(v11520)
  t595 = (v11535 & 0x1fffffff)
  t596 = (v11526 + extract<31:0>(v11485))
  t597 = (v11554 & 0x1fffffff)
  t598 = (v11546 - v11565)
  t599 = extract<31:0>((v11485 + v11413))
  t600 = (v11583 & 0x1fffffff)
  t601 = (v11451 + 0x5a0bc00)
  t602 = (v11662 & 0x1fffffff)
  t603 = (v11673 - 0x5a0bc00)
  t604 = extract<31:0>((v11555 + v11696))
  t605 = (v11698 & 0x1fffffff)
  t606 = extract<31:0>(v11696)
  t607 = extract<31:0>((v11696 + v11555))
  t608 = (v11720 + 0xb)
  t609 = (v11723 & 0x1fffffff)
  t610 = (v11732 - 0xb)
  t611 = (extract<31:0>(v11389) - extract<31:0>(v11779))
  t612 = -(extract<31:0>(v11779))
  t613 = (v11790 & 0x1fffffff)
  t614 = (v11781 & 0x1fffffff)
  t615 = (v11801 - v11809)
  t616 = (extract<31:0>(v11422) + extract<31:0>(v11834))
  t617 = (v11836 & 0x1fffffff)
  t618 = (v11836 - extract<31:0>(v11413))
  t619 = (v11877 - extract<31:0>(v11875))
  t620 = (v11886 & 0x1fffffff)
  t621 = (extract<31:0>(v11413) + extract<31:0>(v11875))
  t622 = -(v11903)
  t623 = (v11912 & 0x1fffffff)
  t624 = (v11921 - v11895)
  t625 = (((((((~(v11479) & ~(v11483)) == 1) ? 0x1 : 0x0) & ((v11591 == 1) ? 0x1 : 0x0)) | (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11382)) - (((((v11516 == 0) ? 0x1 : 0x0) & ((v11614 == 1) ? 0x1 : 0x0)) | ((v11614 == 0) ? 0x1 : 0x0)) + extract<7:0>(v11634)))
  t626 = zext<?>(v12002)
  t627 = extract<31:0>(v11772)
  t628 = extract<63:56>(v12359)
  t629 = extract<55:48>(v12359)
  t630 = extract<47:40>(v12359)
  t631 = extract<39:32>(v12359)
  t632 = extract<31:24>(v12359)
  t633 = extract<23:16>(v12359)
  t634 = extract<15:8>(v12359)
  t635 = extract<63:56>(v12385)
  t636 = extract<55:48>(v12385)
  t637 = extract<47:40>(v12385)
  t638 = extract<39:32>(v12385)
  t639 = extract<31:24>(v12385)
  t640 = extract<23:16>(v12385)
  t641 = extract<15:8>(v12385)
  t642 = extract<63:56>(v12398)
  t643 = extract<55:48>(v12398)
  t644 = extract<47:40>(v12398)
  t645 = extract<39:32>(v12398)
  t646 = extract<31:24>(v12398)
  t647 = extract<23:16>(v12398)
  t648 = extract<15:8>(v12398)
  t649 = extract<63:56>(v12422)
  t650 = extract<55:48>(v12422)
  t651 = extract<47:40>(v12422)
  t652 = extract<39:32>(v12422)
  t653 = extract<31:24>(v12422)
  t654 = extract<23:16>(v12422)
  t655 = extract<15:8>(v12422)
  t656 = zext<?>(v12487)
  t657 = extract<63:56>(v12674)
  t658 = extract<55:48>(v12674)
  t659 = extract<47:40>(v12674)
  t660 = extract<39:32>(v12674)
  t661 = extract<31:24>(v12674)
  t662 = extract<23:16>(v12674)
  t663 = extract<15:8>(v12674)
  t664 = extract<63:56>(v12928)
  t665 = extract<55:48>(v12928)
  t666 = extract<47:40>(v12928)
  t667 = extract<39:32>(v12928)
  t668 = extract<31:24>(v12928)
  t669 = extract<23:16>(v12928)
  t670 = extract<15:8>(v12928)
  t671 = extract<63:56>(v12997)
  t672 = extract<55:48>(v12997)
  t673 = extract<47:40>(v12997)
  t674 = extract<39:32>(v12997)
  t675 = extract<31:24>(v12997)
  t676 = extract<23:16>(v12997)
  t677 = extract<15:8>(v12997)
  t678 = extract<63:56>(v13289)
  t679 = extract<55:48>(v13289)
  t680 = extract<47:40>(v13289)
  t681 = extract<39:32>(v13289)
  t682 = extract<31:24>(v13289)
  t683 = extract<23:16>(v13289)
  t684 = extract<15:8>(v13289)
  t685 = extract<7:0>(v13460)
  t686 = (0x2 * extract<7:0>(v13460))
  t687 = (0x3 * extract<7:0>(v13460))
  t688 = (0x4 * extract<7:0>(v13460))
  t689 = (0x5 * extract<7:0>(v13460))
  t690 = (0x6 * extract<7:0>(v13460))
  t691 = (0x7 * extract<7:0>(v13460))
  t692 = (0x8 * extract<7:0>(v13460))
  t693 = (0x9 * extract<7:0>(v13460))
  t694 = (0xa * extract<7:0>(v13460))
  t695 = (0xb * extract<7:0>(v13460))
  t696 = (0xc * extract<7:0>(v13460))
  t697 = (0xd * extract<7:0>(v13460))
  t698 = (0xe * extract<7:0>(v13460))
  t699 = (0xf * extract<7:0>(v13460))
  t700 = (0x10 * extract<7:0>(v13460))
  t701 = (0x11 * extract<7:0>(v13460))
  t702 = (0x12 * extract<7:0>(v13460))
  t703 = (0x13 * extract<7:0>(v13460))
  t704 = (0x14 * extract<7:0>(v13460))
  t705 = (0x15 * extract<7:0>(v13460))
  t706 = (0x16 * extract<7:0>(v13460))
  t707 = (0x17 * extract<7:0>(v13460))
  t708 = (0x18 * extract<7:0>(v13460))
  t709 = (0x19 * extract<7:0>(v13460))
  t710 = (0x1a * extract<7:0>(v13460))
  t711 = (0x1b * extract<7:0>(v13460))
  t712 = (0x1c * extract<7:0>(v13460))
  t713 = (0x1d * extract<7:0>(v13460))
  t714 = (0x1e * extract<7:0>(v13460))
  t715 = (0x1f * extract<7:0>(v13460))
  t716 = (0x20 * extract<7:0>(v13460))
  t717 = (0x21 * extract<7:0>(v13460))
  t718 = (0x22 * extract<7:0>(v13460))
  t719 = (0x23 * extract<7:0>(v13460))
  t720 = (0x24 * extract<7:0>(v13460))
  t721 = (0x25 * extract<7:0>(v13460))
  t722 = (0x26 * extract<7:0>(v13460))
  t723 = (0x27 * extract<7:0>(v13460))
  t724 = (0x28 * extract<7:0>(v13460))
  t725 = (0x29 * extract<7:0>(v13460))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e06b72: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426ae2c5: mov rbp, rsp
    rbp = v2770;

    // 0x1426ae2cf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426ae2da: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426ae2e3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426ae2fb: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426ae30a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1426ae312: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1426ae32c: mov rsi, rdx
    rsi = v2878;

    // 0x1426ae33a: mov rdx, rcx
    rdx = v2857;

    // 0x1426ae33d: mov rdi, rcx
    rdi = v2857;

    // 0x1426ae35a: mov r15, rdx
    r15 = v2910;

    // 0x1426ae36a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1426ae37d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1426ae38c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1426ae398: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1426ae3a7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1426ae3b3: movzx eax, byte ptr [r12 + 0x120]
    rax = t1;

    // 0x1426ae3c0: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1426ae3cf: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1426ae3de: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1426ae40c: mov r9, rax
    r9 = v3093;

    // 0x1426ae420: mov rbx, rsi
    rbx = v3069;

    // 0x1426ae423: xor rbx, r10
    rbx = v3122;

    // 0x1426ae42a: mov rcx, rbx
    rcx = v3133;

    // 0x1426ae431: mov r8, rbx
    r8 = v3133;

    // 0x1426ae459: mov rbx, rsi
    rbx = v3069;

    // 0x1426ae45c: xor rbx, r10
    rbx = v3183;

    // 0x1426ae463: mov rcx, rbx
    rcx = v3194;

    // 0x1426ae46a: mov r9, rbx
    r9 = v3194;

    // 0x1426ae488: mov rbx, rsi
    rbx = v3069;

    // 0x1426ae48b: xor rbx, r10
    rbx = v3241;

    // 0x1426ae492: mov rcx, rbx
    rcx = v3252;

    // 0x1426ae499: mov r14, rbx
    r14 = v3252;

    // 0x1426ae4c9: or r9, rcx
    r9 = v3283;

    // 0x1426ae4d9: xor rsi, r9
    rsi = v3333;

    // 0x1426ae4e0: mov rcx, rsi
    rcx = v3342;

    // 0x1426ae4e7: mov r14, rsi
    r14 = v3342;

    // 0x1426ae518: mov r10, r15
    r10 = v2935;

    // 0x1426ae52c: imul rdi, r11
    rdi = v3164;

    // 0x1426ae554: mov r8, rax
    r8 = v3093;

    // 0x1426ae564: mov r14, rdi
    r14 = v3470;

    // 0x1426ae567: xor r14, rbx
    r14 = v3491;

    // 0x1426ae56e: mov rcx, r14
    rcx = v3502;

    // 0x1426ae575: mov r9, r14
    r9 = v3502;

    // 0x1426ae59d: mov r14, rdi
    r14 = v3470;

    // 0x1426ae5a0: xor r14, rbx
    r14 = v3552;

    // 0x1426ae5a7: mov rcx, r14
    rcx = v3563;

    // 0x1426ae5ae: mov r8, r14
    r8 = v3563;

    // 0x1426ae5d9: mov r14, rdi
    r14 = v3470;

    // 0x1426ae5dc: xor r14, r9
    r14 = v3619;

    // 0x1426ae5e3: mov rcx, r14
    rcx = v3630;

    // 0x1426ae5ea: mov r15, r14
    r15 = v3630;

    // 0x1426ae60e: or rcx, rbx
    rcx = v3612;

    // 0x1426ae61f: xor rdi, rbx
    rdi = v3702;

    // 0x1426ae626: mov rcx, rdi
    rcx = v3711;

    // 0x1426ae62d: mov r14, rdi
    r14 = v3711;

    // 0x1426ae666: mov rdx, rbx
    rdx = v3777;

    // 0x1426ae66c: imul rsi, rdx
    rsi = v3533;

    // 0x1426ae68e: mov r9, rsi
    r9 = v3829;

    // 0x1426ae691: xor r9, r8
    r9 = v3831;

    // 0x1426ae698: mov rcx, r9
    rcx = v3842;

    // 0x1426ae69f: mov rdi, r9
    rdi = v3842;

    // 0x1426ae6ba: mov r14, rsi
    r14 = v3829;

    // 0x1426ae6bd: xor r14, r9
    r14 = v3882;

    // 0x1426ae6c4: mov rcx, r14
    rcx = v3893;

    // 0x1426ae6cb: mov r8, r14
    r8 = v3893;

    // 0x1426ae6f6: mov r9, rsi
    r9 = v3829;

    // 0x1426ae6f9: xor r9, rdi
    r9 = v3949;

    // 0x1426ae700: mov rcx, r9
    rcx = v3960;

    // 0x1426ae707: mov r14, r9
    r14 = v3960;

    // 0x1426ae728: mov r11, qword ptr [rbp - 0x38]
    r11 = v3003;

    // 0x1426ae72c: mov r10, r11
    r10 = v4016;

    // 0x1426ae72f: mov r14, r13
    r14 = v3827;

    // 0x1426ae732: sub r10, r13
    r10 = t2;

    // 0x1426ae74a: sub rax, r11
    rax = t3;

    // 0x1426ae74d: mov r11, rax
    r11 = v4041;

    // 0x1426ae76e: or rcx, r15
    rcx = v3942;

    // 0x1426ae77f: xor rsi, r15
    rsi = v4099;

    // 0x1426ae786: mov rcx, rsi
    rcx = v4108;

    // 0x1426ae794: mov r12, rsi
    r12 = v4108;

    // 0x1426ae7cc: add rsi, r10
    rsi = t4;

    // 0x1426ae7d3: or rdx, r13
    rdx = v3804;

    // 0x1426ae7d6: add rax, r11
    rax = t5;

    // 0x1426ae7dd: imul rdx, rax
    rdx = v4228;

    // 0x1426ae7e1: add rdx, rsi
    rdx = t6;

    // 0x1426ae7e4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2878;

    // 0x1426ae7fa: mov r9, rax
    r9 = v4265;

    // 0x1426ae7fd: xor r9, rsi
    r9 = v4267;

    // 0x1426ae804: mov rcx, r9
    rcx = v4278;

    // 0x1426ae80b: mov r8, r9
    r8 = v4278;

    // 0x1426ae826: mov r15, rax
    r15 = v4265;

    // 0x1426ae829: xor r15, r9
    r15 = v4318;

    // 0x1426ae830: mov rcx, r15
    rcx = v4329;

    // 0x1426ae837: mov rsi, r15
    rsi = v4329;

    // 0x1426ae855: mov rdx, rax
    rdx = v4265;

    // 0x1426ae858: xor rdx, r9
    rdx = v4376;

    // 0x1426ae85f: mov rcx, rdx
    rcx = v4387;

    // 0x1426ae866: mov r15, rdx
    r15 = v4387;

    // 0x1426ae897: or rdx, rcx
    rdx = v4418;

    // 0x1426ae8a8: xor rax, rdx
    rax = v4468;

    // 0x1426ae8af: mov rcx, rax
    rcx = v4477;

    // 0x1426ae8b6: mov r9, rax
    r9 = v4477;

    // 0x1426ae8df: or r13, qword ptr [rbp - 0x18]
    r13 = v4185;

    // 0x1426ae8e6: or r13, rcx
    r13 = v4557;

    // 0x1426ae8e9: mov rax, r13
    rax = v4564;

    // 0x1426ae8ec: mov rcx, r11
    rcx = v4049;

    // 0x1426ae8f3: imul rax, r11
    rax = v4049;

    // 0x1426ae8f7: mov r11, r10
    r11 = v4022;

    // 0x1426ae8fe: add rax, r10
    rax = t7;

    // 0x1426ae905: mov r14, rdi
    r14 = v4259;

    // 0x1426ae91d: mov r12, qword ptr [rbp - 0x80]
    r12 = v2859;

    // 0x1426ae924: mov rax, rcx
    rax = v4573;

    // 0x1426ae927: sub rax, rsi
    rax = t8;

    // 0x1426ae934: mov rbx, rdx
    rbx = v4619;

    // 0x1426ae937: xor rbx, r9
    rbx = v4642;

    // 0x1426ae93e: mov rcx, rbx
    rcx = v4653;

    // 0x1426ae945: mov r10, rbx
    r10 = v4653;

    // 0x1426ae959: add r8, rax
    r8 = t9;

    // 0x1426ae96d: mov rbx, rdx
    rbx = v4619;

    // 0x1426ae970: xor rbx, rax
    rbx = v4703;

    // 0x1426ae977: mov rcx, rbx
    rcx = v4714;

    // 0x1426ae97e: mov r9, rbx
    r9 = v4714;

    // 0x1426ae99c: mov rbx, rdx
    rbx = v4619;

    // 0x1426ae99f: xor rbx, rax
    rbx = v4761;

    // 0x1426ae9a6: mov rcx, rbx
    rcx = v4772;

    // 0x1426ae9ad: mov r15, rbx
    r15 = v4772;

    // 0x1426ae9b4: shr r15, cl
    r15 = v4787;

    // 0x1426ae9dd: or rax, rcx
    rax = v4803;

    // 0x1426ae9ed: xor rdx, rax
    rdx = v4853;

    // 0x1426ae9f4: mov rcx, rdx
    rcx = v4862;

    // 0x1426ae9fb: mov r9, rdx
    r9 = v4862;

    // 0x1426aea27: add rsi, r11
    rsi = t10;

    // 0x1426aea34: add rcx, rsi
    rcx = t11;

    // 0x1426aea37: imul r8, rdi
    r8 = v4684;

    // 0x1426aea3b: add rcx, r8
    rcx = t12;

    // 0x1426aea7b: mov rsi, r12
    rsi = v4623;

    // 0x1426aea7e: mov r14, qword ptr [rbp - 0x78]
    r14 = v2935;

    // 0x1426aea9f: mov rax, qword ptr [rbp - 0x40]
    rax = v3093;

    // 0x1426aeac8: mov r13, rdx
    r13 = v5082;

    // 0x1426aeacb: xor r13, r9
    r13 = v5084;

    // 0x1426aead2: mov rcx, r13
    rcx = v5095;

    // 0x1426aead9: mov rbx, r13
    rbx = v5095;

    // 0x1426aeaed: mov rax, rdx
    rax = v5082;

    // 0x1426aeaf0: xor rax, rsi
    rax = v5124;

    // 0x1426aeaf7: mov rcx, rax
    rcx = v5135;

    // 0x1426aeafe: mov r8, rax
    r8 = v5135;

    // 0x1426aeb30: mov r8, rdx
    r8 = v5082;

    // 0x1426aeb33: xor r8, rsi
    r8 = v5202;

    // 0x1426aeb3a: mov rcx, r8
    rcx = v5213;

    // 0x1426aeb41: mov r9, r8
    r9 = v5213;

    // 0x1426aeb6d: or rcx, rax
    rcx = v5195;

    // 0x1426aeb7e: xor rdx, rax
    rdx = v5300;

    // 0x1426aeb85: mov rcx, rdx
    rcx = v5309;

    // 0x1426aeb8c: mov rsi, rdx
    rsi = v5309;

    // 0x1426aebb8: or rax, rdi
    rax = v5370;

    // 0x1426aebbb: mov r13, rax
    r13 = v5377;

    // 0x1426aebc1: mov rbx, r14
    rbx = v5031;

    // 0x1426aebc4: sub r10, r12
    r10 = v5386;

    // 0x1426aebde: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3017;

    // 0x1426aebe2: mov rsi, rdi
    rsi = v5416;

    // 0x1426aebe5: xor rsi, rax
    rsi = t13;

    // 0x1426aebe8: imul rsi, rax
    rsi = t14;

    // 0x1426aebec: mov rcx, rsi
    rcx = v5427;

    // 0x1426aebef: shr rcx, 0x3c
    rcx = t15;

    // 0x1426aebf3: mov rdx, rsi
    rdx = v5427;

    // 0x1426aebf6: shr rdx, 0x20
    rdx = t16;

    // 0x1426aebfa: shr rdx, cl
    rdx = t17;

    // 0x1426aebfd: imul r11, r13
    r11 = v5072;

    // 0x1426aec04: xor rdx, rsi
    rdx = t18;

    // 0x1426aec07: imul rdx, rax
    rdx = t19;

    // 0x1426aec15: mov rsi, rdi
    rsi = v5416;

    // 0x1426aec18: mov r11, rdi
    r11 = v5416;

    // 0x1426aec1b: xor rsi, rax
    rsi = t20;

    // 0x1426aec1e: imul rsi, rax
    rsi = t21;

    // 0x1426aec22: mov rcx, rsi
    rcx = v5492;

    // 0x1426aec25: shr rcx, 0x3c
    rcx = t22;

    // 0x1426aec29: mov r9, rsi
    r9 = v5492;

    // 0x1426aec2c: shr r9, 0x20
    r9 = t23;

    // 0x1426aec30: shr r9, cl
    r9 = t24;

    // 0x1426aec33: xor r9, rsi
    r9 = t25;

    // 0x1426aec36: imul r9, rax
    r9 = t26;

    // 0x1426aec3a: xor r9, rdx
    r9 = t27;

    // 0x1426aec47: xor rdi, rax
    rdi = t28;

    // 0x1426aec4a: imul rdi, rax
    rdi = t29;

    // 0x1426aec4e: mov rcx, rdi
    rcx = v5548;

    // 0x1426aec51: shr rcx, 0x3c
    rcx = t30;

    // 0x1426aec55: mov rsi, rdi
    rsi = v5548;

    // 0x1426aec58: shr rsi, 0x20
    rsi = t31;

    // 0x1426aec5c: shr rsi, cl
    rsi = t32;

    // 0x1426aec69: xor r10, r9
    r10 = t33;

    // 0x1426aec6c: xor rsi, rdi
    rsi = t34;

    // 0x1426aec6f: imul rsi, rax
    rsi = t35;

    // 0x1426aec73: xor rsi, rdx
    rsi = t36;

    // 0x1426aec80: mov r9, r11
    r9 = v5483;

    // 0x1426aec83: xor r9, rax
    r9 = t37;

    // 0x1426aec86: imul r9, rax
    r9 = t38;

    // 0x1426aec8a: mov rcx, r9
    rcx = v5615;

    // 0x1426aec8d: shr rcx, 0x3c
    rcx = t39;

    // 0x1426aec91: mov rdi, r9
    rdi = v5615;

    // 0x1426aec94: shr rdi, 0x20
    rdi = t40;

    // 0x1426aec98: shr rdi, cl
    rdi = t41;

    // 0x1426aeca5: xor rcx, rsi
    rcx = t42;

    // 0x1426aeca8: or rcx, r10
    rcx = t43;

    // 0x1426aecab: xor rdi, r9
    rdi = t44;

    // 0x1426aecae: imul rdi, rax
    rdi = t45;

    // 0x1426aecb2: xor rdi, rdx
    rdi = t46;

    // 0x1426aecbf: xor rax, rdi
    rax = t47;

    // 0x1426aecc2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2878;

    // 0x1426aecca: or rax, rcx
    rax = t48;

    // 0x1426aeccd: sete al
    rax = t49;

    // 0x1426aecda: mov r11, qword ptr [rbp - 0x80]
    r11 = v2859;

    // 0x1426aed0f: imul rdx, r13
    rdx = v5725;

    // 0x1426aed23: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3093;

    // 0x1426aed27: mov rdx, rsi
    rdx = v5774;

    // 0x1426aed4a: imul rdi, r13
    rdi = v5788;

    // 0x1426aed5e: mov rdi, rsi
    rdi = v5774;

    // 0x1426aed85: imul r9, r13
    r9 = v5847;

    // 0x1426aed8c: mov rsi, rdx
    rsi = v5888;

    // 0x1426aed8f: mov rcx, r13
    rcx = v5384;

    // 0x1426aed92: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4049;

    // 0x1426aed97: add rcx, qword ptr [rbp - 0x30]
    rcx = t50;

    // 0x1426aed9b: mov r9, rcx
    r9 = v5904;

    // 0x1426aed9e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4228;

    // 0x1426aeda2: imul rcx, r13
    rcx = v5914;

    // 0x1426aeda6: add rcx, qword ptr [rbp - 0x48]
    rcx = t51;

    // 0x1426aedaa: mov rdi, rcx
    rdi = v5920;

    // 0x1426aedad: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3030;

    // 0x1426aedb4: sub al, cl
    rax = t52;

    // 0x1426aedb6: mov rdx, r15
    rdx = v5687;

    // 0x1426aedb9: mul dl
    rax = t53;

    // 0x1426aedbb: add al, cl
    rax = t54;

    // 0x1426aede7: mov rbx, r11
    rbx = v5704;

    // 0x1426aee0d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5269;

    // 0x1426aee11: lea rcx, [rcx + r12]
    rcx = v5733;

    // 0x1426aee49: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2977;

    // 0x1426aee4d: mov r8, rdx
    r8 = v6109;

    // 0x1426aee50: xor r8, rdi
    r8 = v6107;

    // 0x1426aee57: mov rcx, r8
    rcx = v6120;

    // 0x1426aee5e: mov rax, r8
    rax = v6120;

    // 0x1426aee75: mov r11, rdx
    r11 = v6109;

    // 0x1426aee78: mov r9, rdx
    r9 = v6109;

    // 0x1426aee7b: xor r11, r8
    r11 = v6156;

    // 0x1426aee82: mov rcx, r11
    rcx = v6169;

    // 0x1426aee89: mov rdx, r11
    rdx = v6169;

    // 0x1426aeeab: mov r8, r9
    r8 = v6160;

    // 0x1426aeeae: mov r12, r9
    r12 = v6160;

    // 0x1426aeeb1: xor r8, rdi
    r8 = v6220;

    // 0x1426aeeb8: mov rcx, r8
    rcx = v6233;

    // 0x1426aeebf: mov r11, r8
    r11 = v6233;

    // 0x1426aeee0: mov r9, rdx
    r9 = v6209;

    // 0x1426aef1c: mov r11, rax
    r11 = v6317;

    // 0x1426aef26: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4049;

    // 0x1426aef2a: add rdi, rdx
    rdi = t55;

    // 0x1426aef2f: or r8, rcx
    r8 = v6264;

    // 0x1426aef40: mov rdx, r12
    rdx = v6224;

    // 0x1426aef43: xor rdx, r8
    rdx = v6384;

    // 0x1426aef4a: mov rcx, rdx
    rcx = v6395;

    // 0x1426aef51: mov rax, rdx
    rax = v6395;

    // 0x1426aef79: mov rax, qword ptr [r14 + rcx]
    rax = t56;

    // 0x1426aef88: mov r14, rcx
    r14 = v6452;

    // 0x1426aef98: add r15, r13
    r15 = v6011;

    // 0x1426aef9b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2857;

    // 0x1426aefa6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3003;

    // 0x1426aefaa: sub rcx, rdx
    rcx = t57;

    // 0x1426aefad: add rcx, r11
    rcx = t58;

    // 0x1426aefb0: mov rsi, rcx
    rsi = v6513;

    // 0x1426aefbd: add rcx, rsi
    rcx = t59;

    // 0x1426aefc0: imul rdi, r9
    rdi = v6360;

    // 0x1426aefc8: add rcx, rdi
    rcx = t60;

    // 0x1426aefd8: mov r12, qword ptr [rbp - 0x40]
    r12 = v3093;

    // 0x1426aefdc: mov rsi, r12
    rsi = v6565;

    // 0x1426aeff2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5007;

    // 0x1426aeffa: sub rax, rcx
    rax = v6587;

    // 0x1426af00a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5384;

    // 0x1426af00e: imul r8, r13
    r8 = v6579;

    // 0x1426af015: add rcx, rdx
    rcx = v6501;

    // 0x1426af018: mov r11, qword ptr [rbp - 0x10]
    r11 = v2878;

    // 0x1426af020: add rcx, rsi
    rcx = v6633;

    // 0x1426af023: mov r15, r14
    r15 = v6478;

    // 0x1426af026: mov rax, qword ptr [rbp - 0x68]
    rax = v5962;

    // 0x1426af02a: mov rax, qword ptr [rax + r14]
    rax = v6454;

    // 0x1426af032: mov rax, qword ptr [rbp - 0x30]
    rax = v5977;

    // 0x1426af036: movzx eax, word ptr [rax + r14]
    rax = t61;

    // 0x1426af03f: mov rax, qword ptr [rbp - 0x58]
    rax = v5992;

    // 0x1426af043: mov rax, qword ptr [rax + r14]
    rax = v6454;

    // 0x1426af069: mov rcx, r12
    rcx = v6565;

    // 0x1426af07c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2935;

    // 0x1426af090: imul rdx, r9
    rdx = v6729;

    // 0x1426af0a4: mov rdx, r12
    rdx = v6565;

    // 0x1426af0be: add r15, rcx
    r15 = v6655;

    // 0x1426af0c1: sub rax, rcx
    rax = v6798;

    // 0x1426af0d1: imul r8, r13
    r8 = v6790;

    // 0x1426af0e2: mov r13, rbx
    r13 = v6009;

    // 0x1426af10c: mov rsi, r11
    rsi = v6641;

    // 0x1426af11c: mov r10, qword ptr [rbp - 0x38]
    r10 = v6676;

    // 0x1426af120: shr r10d, cl
    r10 = t62;

    // 0x1426af127: sub r10, r14
    r10 = v6924;

    // 0x1426af12e: add r10, r14
    r10 = v6706;

    // 0x1426af131: mov r11, r12
    r11 = v6565;

    // 0x1426af138: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6484;

    // 0x1426af13c: imul rcx, rbx
    rcx = v6964;

    // 0x1426af149: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6070;

    // 0x1426af15a: imul rdx, r12
    rdx = v6991;

    // 0x1426af16f: mov rsi, r14
    rsi = v6706;

    // 0x1426af181: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2977;

    // 0x1426af226: imul rsi, rbx
    rsi = v7313;

    // 0x1426af230: imul rax, r12
    rax = v7327;

    // 0x1426af234: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2857;

    // 0x1426af26d: add rcx, rax
    rcx = v7378;

    // 0x1426af270: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6317;

    // 0x1426af27a: mov rsi, rcx
    rsi = v7407;

    // 0x1426af28a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6326;

    // 0x1426af294: imul rdi, rbx
    rdi = v7439;

    // 0x1426af29b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4053;

    // 0x1426af2a5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5007;

    // 0x1426af2ad: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4032;

    // 0x1426af2b7: sub rcx, rax
    rcx = v7477;

    // 0x1426af2ba: mov r8, rcx
    r8 = v7485;

    // 0x1426af2ca: imul r9, qword ptr [rbp - 0x18]
    r9 = v7461;

    // 0x1426af2d5: add rsi, rax
    rsi = v7517;

    // 0x1426af2d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v2878;

    // 0x1426af2e0: add rsi, rcx
    rsi = v7525;

    // 0x1426af325: mov r15, r13
    r15 = v6850;

    // 0x1426af32b: sub rcx, rsi
    rcx = v7609;

    // 0x1426af342: add rax, rsi
    rax = v7635;

    // 0x1426af356: add rcx, rdi
    rcx = v7653;

    // 0x1426af36a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2977;

    // 0x1426af36e: mov rdi, rdx
    rdi = v7686;

    // 0x1426af371: xor rdi, rax
    rdi = v7684;

    // 0x1426af378: mov rcx, rdi
    rcx = v7697;

    // 0x1426af37f: mov rsi, rdi
    rsi = v7697;

    // 0x1426af393: mov r9, rdx
    r9 = v7686;

    // 0x1426af396: mov r10, rdx
    r10 = v7686;

    // 0x1426af399: xor r9, r8
    r9 = v7726;

    // 0x1426af3a0: mov rcx, r9
    rcx = v7739;

    // 0x1426af3a7: mov rdx, r9
    rdx = v7739;

    // 0x1426af3c9: mov r8, r10
    r8 = v7730;

    // 0x1426af3cc: xor r8, rdi
    r8 = v7790;

    // 0x1426af3d3: mov rcx, r8
    rcx = v7801;

    // 0x1426af3da: mov rax, r8
    rax = v7801;

    // 0x1426af3f8: mov r8, r10
    r8 = v7730;

    // 0x1426af3fb: xor r8, rdi
    r8 = v7848;

    // 0x1426af402: mov rcx, r8
    rcx = v7859;

    // 0x1426af409: mov r9, r8
    r9 = v7859;

    // 0x1426af468: mov r9, r10
    r9 = v7730;

    // 0x1426af46b: xor r9, r8
    r9 = v7979;

    // 0x1426af472: mov rcx, r9
    rcx = v7990;

    // 0x1426af479: mov r11, r9
    r11 = v7990;

    // 0x1426af4b8: mov r10, qword ptr [rbp - 0x98]
    r10 = v2831;

    // 0x1426af4bf: mov r8, r10
    r8 = v8070;

    // 0x1426af4c9: mov rcx, r8
    rcx = v8081;

    // 0x1426af4d0: mov rdi, r8
    rdi = v8081;

    // 0x1426af4e4: mov r11, r10
    r11 = v8070;

    // 0x1426af4ee: mov rcx, r11
    rcx = v8121;

    // 0x1426af4f5: mov r14, r11
    r14 = v8121;

    // 0x1426af51d: mov r13, rcx
    r13 = v8181;

    // 0x1426af531: mov r8, r10
    r8 = v8070;

    // 0x1426af53b: mov rcx, r8
    rcx = v8212;

    // 0x1426af542: mov r9, r8
    r9 = v8212;

    // 0x1426af574: mov r8, r10
    r8 = v8070;

    // 0x1426af57e: mov rcx, r8
    rcx = v8290;

    // 0x1426af585: mov r9, r8
    r9 = v8290;

    // 0x1426af5b8: mov r9, qword ptr [rbp - 0x48]
    r9 = v6053;

    // 0x1426af5c9: sub r14, rbx
    r14 = v8383;

    // 0x1426af5df: mov r13, rdx
    r13 = v8429;

    // 0x1426af5ec: mov r8, r10
    r8 = v8070;

    // 0x1426af5f6: mov rcx, r8
    rcx = v8444;

    // 0x1426af5fd: mov rdx, r8
    rdx = v8444;

    // 0x1426af61b: add r14, rbx
    r14 = v8357;

    // 0x1426af61e: mov rcx, rdx
    rcx = v8491;

    // 0x1426af621: sub rcx, r14
    rcx = v8517;

    // 0x1426af635: mov rbx, r13
    rbx = v8473;

    // 0x1426af63c: add rax, r14
    rax = v8509;

    // 0x1426af649: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2977;

    // 0x1426af64d: xor rdi, rsi
    rdi = v8562;

    // 0x1426af654: mov rcx, rdi
    rcx = v8573;

    // 0x1426af65b: mov rdx, rdi
    rdx = v8573;

    // 0x1426af67a: mov r13, qword ptr [rbp - 0x20]
    r13 = v6484;

    // 0x1426af67e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5007;

    // 0x1426af694: sub rcx, rax
    rcx = v8651;

    // 0x1426af69f: mov r14, rsi
    r14 = v8661;

    // 0x1426af6a6: mov rsi, rdx
    rsi = v8613;

    // 0x1426af6a9: sub rsi, rax
    rsi = v8680;

    // 0x1426af6ac: sub rsi, rcx
    rsi = v8682;

    // 0x1426af6bf: mov r8, qword ptr [rbp - 0x10]
    r8 = v2878;

    // 0x1426af6c6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5384;

    // 0x1426af6dd: add r8, rdi
    r8 = v8739;

    // 0x1426af6ea: sub r9, r8
    r9 = v8764;

    // 0x1426af6f9: add r8, r9
    r8 = v8787;

    // 0x1426af706: sub rsi, r8
    rsi = v8799;

    // 0x1426af709: add rax, qword ptr [rbp - 0x138]
    rax = v2792;

    // 0x1426af710: add rax, rcx
    rax = v8809;

    // 0x1426af713: add rax, rdi
    rax = v8817;

    // 0x1426af716: add rax, r9
    rax = v8825;

    // 0x1426af72a: add rcx, rsi
    rcx = v8843;

    // 0x1426af731: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x1426af735: sub rdx, r10
    rdx = t63;

    // 0x1426af738: or r12, r11
    r12 = v8376;

    // 0x1426af73b: or r12, rbx
    r12 = v8541;

    // 0x1426af749: lea r15, [r10 + r12]
    r15 = v8070;

    // 0x1426af74d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6879;

    // 0x1426af75b: add r12, rbx
    r12 = v8925;

    // 0x1426af75e: sub rdx, r12
    rdx = v8876;

    // 0x1426af76a: mov r12, qword ptr [rbp - 0x60]
    r12 = v6706;

    // 0x1426af791: mov r14, r12
    r14 = v8951;

    // 0x1426af798: mov rax, r12
    rax = v8951;

    // 0x1426af7ec: mov rax, r12
    rax = v8951;

    // 0x1426af7ef: mov r13, r12
    r13 = v8951;

    // 0x1426af83a: add rbx, r15
    rbx = v8913;

    // 0x1426af83d: add rbx, rdx
    rbx = v9270;

    // 0x1426af869: imul rax, qword ptr [rbp - 0x70]
    rax = t64;

    // 0x1426af873: sub rax, rbx
    rax = t65;

    // 0x1426af876: sub rax, r10
    rax = v9338;

    // 0x1426af879: add r10, rbx
    r10 = v9278;

    // 0x1426af881: add r10, rax
    r10 = v9354;

    // 0x1426af890: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v2844;

    // 0x1426af897: mov eax, r15d
    rax = t66;

    // 0x1426af89a: and eax, edx
    rax = t67;

    // 0x1426af89c: add eax, eax
    rax = t68;

    // 0x1426af89e: lea esi, [r15 + rdx]
    rsi = t69;

    // 0x1426af8a7: and esi, edi
    rsi = t70;

    // 0x1426af8a9: neg eax
    rax = t71;

    // 0x1426af8ab: lea ecx, [r15 + rax]
    rcx = t72;

    // 0x1426af8af: add ecx, 0xc1b624f
    rcx = t73;

    // 0x1426af8b5: and ecx, edi
    rcx = t74;

    // 0x1426af8b7: mov r8, r15
    r8 = v9387;

    // 0x1426af8ba: shr r8, 0x1d
    r8 = t75;

    // 0x1426af8be: mov rdi, r15
    rdi = v9387;

    // 0x1426af8c1: shr rdi, 0x1c
    rdi = t76;

    // 0x1426af8c5: and edi, 0x13d03fd0
    rdi = t77;

    // 0x1426af8cf: setb al
    rax = t78;

    // 0x1426af8d6: seta dl
    rdx = t79;

    // 0x1426af8d9: add r8d, eax
    r8 = t80;

    // 0x1426af8e2: lea esi, [r8 + r10]
    rsi = t81;

    // 0x1426af8e6: mov r11d, esi
    r11 = t81;

    // 0x1426af8e9: sub esi, edi
    rsi = t82;

    // 0x1426af8eb: sub esi, edx
    rsi = t83;

    // 0x1426af8ed: mov ebx, esi
    rbx = t83;

    // 0x1426af8ef: shl rsi, 0x1d
    rsi = t84;

    // 0x1426af8f3: or rcx, rsi
    rcx = t85;

    // 0x1426af8fb: and r11d, esi
    r11 = t86;

    // 0x1426af8fe: and ebx, esi
    rbx = t87;

    // 0x1426af906: mov r9, r15
    r9 = v9387;

    // 0x1426af909: shr r9, 0x3a
    r9 = t88;

    // 0x1426af90d: mov rsi, r15
    rsi = v9387;

    // 0x1426af910: shr rsi, 0x39
    rsi = t89;

    // 0x1426af914: and sil, 0x34
    rsi = t90;

    // 0x1426af91b: setb r10b
    r10 = t91;

    // 0x1426af926: sete r8b
    r8 = t92;

    // 0x1426af92a: and al, r8b
    rax = t93;

    // 0x1426af92d: or al, r10b
    rax = t94;

    // 0x1426af933: seta bl
    rbx = t95;

    // 0x1426af936: mov r8, qword ptr [rbp - 0x30]
    r8 = v7276;

    // 0x1426af93a: mov r10, qword ptr [rbp - 0x178]
    r10 = v7001;

    // 0x1426af941: mov r11, qword ptr [rbp - 0x170]
    r11 = v7016;

    // 0x1426af94d: or edi, edx
    rdi = t96;

    // 0x1426af94f: neg edi
    rdi = t97;

    // 0x1426af957: sete dil
    rdi = t98;

    // 0x1426af95b: and dl, dil
    rdx = t99;

    // 0x1426af95e: or dl, bl
    rdx = t100;

    // 0x1426af960: or dl, sil
    rdx = t101;

    // 0x1426af963: add al, r9b
    rax = t102;

    // 0x1426af966: sub al, dl
    rax = t103;

    // 0x1426af968: add al, 0x3a
    rax = t104;

    // 0x1426af96a: movzx eax, al
    rax = t105;

    // 0x1426af96d: shl rax, 0x3a
    rax = t106;

    // 0x1426af971: and rcx, r12
    rcx = t107;

    // 0x1426af974: or rcx, rax
    rcx = t108;

    // 0x1426af977: mov rax, qword ptr [rbp - 0x80]
    rax = v2859;

    // 0x1426af989: mov r12, qword ptr [rbp - 0x20]
    r12 = v8635;

    // 0x1426af98d: or rax, r12
    rax = v9769;

    // 0x1426af990: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2818;

    // 0x1426af997: sub r13, rcx
    r13 = t109;

    // 0x1426af99a: imul rax, r13
    rax = v9787;

    // 0x1426af99e: mov r11, r13
    r11 = v9787;

    // 0x1426af9a1: add rcx, rax
    rcx = t110;

    // 0x1426af9a9: mov r13, qword ptr [rbp - 0x190]
    r13 = v6691;

    // 0x1426af9b0: mov edx, r13d
    rdx = t111;

    // 0x1426af9b3: or edx, esi
    rdx = t112;

    // 0x1426af9b5: add esi, r13d
    rsi = t113;

    // 0x1426af9be: and esi, r14d
    rsi = t114;

    // 0x1426af9c1: neg edx
    rdx = t115;

    // 0x1426af9c3: add edx, r13d
    rdx = t116;

    // 0x1426af9c6: add edx, 0xfffffff
    rdx = t117;

    // 0x1426af9cc: and edx, r14d
    rdx = t118;

    // 0x1426af9d4: setb dil
    rdi = t119;

    // 0x1426af9dc: seta bl
    rbx = t120;

    // 0x1426af9e9: mov r9, qword ptr [rbp - 0x168]
    r9 = v7357;

    // 0x1426af9f5: mov esi, edi
    rsi = t121;

    // 0x1426af9f7: sub esi, ebx
    rsi = t122;

    // 0x1426af9f9: mov r8, rsi
    r8 = v9925;

    // 0x1426af9fc: shl r8, 0x1d
    r8 = t123;

    // 0x1426afa00: or rdx, r8
    rdx = t124;

    // 0x1426afa03: mov r8d, r13d
    r8 = t125;

    // 0x1426afa06: shr r8d, 0x1d
    r8 = t126;

    // 0x1426afa0a: mov r9d, edi
    r9 = t127;

    // 0x1426afa0d: add r9d, r8d
    r9 = t128;

    // 0x1426afa10: sete r10b
    r10 = t129;

    // 0x1426afa14: and dil, r10b
    rdi = t130;

    // 0x1426afa1a: seta sil
    rsi = t131;

    // 0x1426afa1e: add r8d, ebx
    r8 = t132;

    // 0x1426afa21: sete r8b
    r8 = t133;

    // 0x1426afa25: and bl, r8b
    rbx = t134;

    // 0x1426afa28: or bl, sil
    rbx = t135;

    // 0x1426afa2b: sub dil, bl
    rdi = t136;

    // 0x1426afa2e: movzx esi, dil
    rsi = t137;

    // 0x1426afa32: shl rsi, 0x3a
    rsi = t138;

    // 0x1426afa40: and rdx, rdi
    rdx = t139;

    // 0x1426afa43: sub rdx, rcx
    rdx = t140;

    // 0x1426afa46: add rdx, rsi
    rdx = t141;

    // 0x1426afa49: mov rsi, r11
    rsi = v9799;

    // 0x1426afa4c: sub rsi, rax
    rsi = t142;

    // 0x1426afa4f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8774;

    // 0x1426afa57: add rcx, rdx
    rcx = v9801;

    // 0x1426afa5a: sub rsi, rdx
    rsi = v10062;

    // 0x1426afa5d: mov r8, qword ptr [rbp - 0x18]
    r8 = v8721;

    // 0x1426afa65: add rsi, rcx
    rsi = v10076;

    // 0x1426afa6f: mov r14, qword ptr [rbp - 0x60]
    r14 = v6706;

    // 0x1426afa73: mov rax, r14
    rax = v10117;

    // 0x1426afa97: mov rax, qword ptr [rbp - 0x98]
    rax = v2831;

    // 0x1426afa9e: sub rax, r14
    rax = v10137;

    // 0x1426afaa1: add rdx, rax
    rdx = v10139;

    // 0x1426afaa4: mov r11, qword ptr [rbp - 0x50]
    r11 = v8661;

    // 0x1426afaa8: mov r10, r11
    r10 = v10155;

    // 0x1426afaab: mov rax, qword ptr [rbp - 0x58]
    rax = v8376;

    // 0x1426afaaf: or r10, rax
    r10 = v10159;

    // 0x1426afab2: or r10, r12
    r10 = v9776;

    // 0x1426afab5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8473;

    // 0x1426afab9: or r10, rsi
    r10 = v10175;

    // 0x1426afac0: mov rbx, r10
    rbx = v10177;

    // 0x1426afac3: or rbx, rdi
    rbx = v10070;

    // 0x1426afac6: or rbx, r8
    rbx = v10092;

    // 0x1426afacd: add rcx, r14
    rcx = v10117;

    // 0x1426afad0: add rbx, rcx
    rbx = v10215;

    // 0x1426afada: mov rcx, rax
    rcx = v10159;

    // 0x1426afadd: mov r10, rax
    r10 = v10159;

    // 0x1426afb00: add rax, r15
    rax = v9387;

    // 0x1426afb0d: imul rcx, r15
    rcx = t143;

    // 0x1426afb11: add rcx, rbx
    rcx = v10272;

    // 0x1426afb18: add rax, rcx
    rax = v10262;

    // 0x1426afb1b: sub rbx, rcx
    rbx = v10258;

    // 0x1426afb1e: mov rcx, rbx
    rcx = v10296;

    // 0x1426afb21: sub rcx, r15
    rcx = t144;

    // 0x1426afb24: mov rdx, r12
    rdx = v9776;

    // 0x1426afb27: mov rsi, r11
    rsi = v10155;

    // 0x1426afb2a: or rdx, r11
    rdx = v10155;

    // 0x1426afb31: sub rcx, rdx
    rcx = v10306;

    // 0x1426afb34: add rcx, r14
    rcx = v10329;

    // 0x1426afb37: add rax, rdx
    rax = v10288;

    // 0x1426afb3a: sub rbx, rdx
    rbx = v10296;

    // 0x1426afb41: mov r11, rdi
    r11 = v10070;

    // 0x1426afb44: add rax, rcx
    rax = v10345;

    // 0x1426afb47: mov rdx, rbx
    rdx = v10353;

    // 0x1426afb4a: sub rdx, rcx
    rdx = v10375;

    // 0x1426afb4d: mov rdi, r8
    rdi = v10092;

    // 0x1426afb54: add rdx, rax
    rdx = v10367;

    // 0x1426afb5e: mov rax, qword ptr [rbp - 0x150]
    rax = v8339;

    // 0x1426afb7a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2964;

    // 0x1426afb81: imul r8, r9
    r8 = t145;

    // 0x1426afb9d: or rdx, r12
    rdx = v10454;

    // 0x1426afba0: imul rdx, r9
    rdx = v10423;

    // 0x1426afbae: mov rax, rdx
    rax = v10474;

    // 0x1426afbb1: imul rax, rsi
    rax = t146;

    // 0x1426afbb5: add rax, r8
    rax = t147;

    // 0x1426afbb8: imul rdx, rcx
    rdx = t148;

    // 0x1426afbc0: imul r8, r9
    r8 = t149;

    // 0x1426afbc4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2859;

    // 0x1426afbce: shr r13, cl
    r13 = t150;

    // 0x1426afbd1: add r8, rdx
    r8 = t151;

    // 0x1426afbd4: add r8, r13
    r8 = t152;

    // 0x1426afbd7: mov rcx, r9
    rcx = v10423;

    // 0x1426afbda: imul rcx, rsi
    rcx = t153;

    // 0x1426afbde: add rcx, rdx
    rcx = t154;

    // 0x1426afbe5: add rax, r8
    rax = v10486;

    // 0x1426afbe8: sub rcx, r8
    rcx = v10550;

    // 0x1426afbef: add rcx, rax
    rcx = v10562;

    // 0x1426afc07: mov r12, qword ptr [rbp - 0x28]
    r12 = v2977;

    // 0x1426afc11: mov rax, qword ptr [rbp - 0x180]
    rax = v8039;

    // 0x1426afc22: or rcx, r10
    rcx = v10627;

    // 0x1426afc33: mov rax, rcx
    rax = v10636;

    // 0x1426afc3a: add rax, r8
    rax = v10607;

    // 0x1426afc6b: add r8, rcx
    r8 = v10656;

    // 0x1426afc73: add rax, r8
    rax = v10705;

    // 0x1426afc8c: seta r9b
    r9 = t155;

    // 0x1426afcae: setne r9b
    r9 = t155;

    // 0x1426afcc9: sete r9b
    r9 = t156;

    // 0x1426afce7: mov r9, qword ptr [rbp - 0x30]
    r9 = v7276;

    // 0x1426afcfd: sub rcx, r8
    rcx = v10656;

    // 0x1426afd00: add rsi, rcx
    rsi = v10871;

    // 0x1426afd03: add r9, rsi
    r9 = v10864;

    // 0x1426afd06: mov r8, r9
    r8 = v10887;

    // 0x1426afd09: add rsi, qword ptr [rbp - 0x38]
    rsi = v6924;

    // 0x1426afd11: add rdx, rcx
    rdx = v10871;

    // 0x1426afd22: add r9, rcx
    r9 = v10871;

    // 0x1426afd25: mov rcx, r8
    rcx = v10895;

    // 0x1426afd2d: add rax, rcx
    rax = v10933;

    // 0x1426afd30: sub rdx, rcx
    rdx = v10909;

    // 0x1426afd33: sub rsi, rcx
    rsi = v10897;

    // 0x1426afd36: sub r9, rcx
    r9 = v10923;

    // 0x1426afd39: mov r13, qword ptr [rbp - 0x20]
    r13 = v8635;

    // 0x1426afd41: add rax, rdx
    rax = v10971;

    // 0x1426afd44: sub rsi, rdx
    rsi = v10953;

    // 0x1426afd47: sub r9, rdx
    r9 = v10961;

    // 0x1426afd4f: add rax, rsi
    rax = v10999;

    // 0x1426afd52: sub r9, rsi
    r9 = v10991;

    // 0x1426afd55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8721;

    // 0x1426afd5d: add r9, rax
    r9 = v11003;

    // 0x1426afd6e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2990;

    // 0x1426afd75: imul rcx, r15
    rcx = t157;

    // 0x1426afd79: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10454;

    // 0x1426afd7d: imul rdx, r15
    rdx = v11037;

    // 0x1426afd8b: mov rax, rdx
    rax = v11045;

    // 0x1426afd8e: imul rax, r10
    rax = t158;

    // 0x1426afd92: add rax, rcx
    rax = t159;

    // 0x1426afd9f: mov r11, r12
    r11 = v10605;

    // 0x1426afda2: xor r11, r8
    r11 = v11065;

    // 0x1426afda9: mov rcx, r11
    rcx = v11076;

    // 0x1426afdb0: mov r10, r11
    r10 = v11076;

    // 0x1426afdb7: shr r10, cl
    r10 = v11091;

    // 0x1426afdbd: mov r11, r12
    r11 = v10605;

    // 0x1426afdca: xor r11, rbx
    r11 = v11114;

    // 0x1426afdd1: mov rcx, r11
    rcx = v11123;

    // 0x1426afdd8: mov r14, r11
    r14 = v11123;

    // 0x1426afe19: imul rcx, r15
    rcx = t160;

    // 0x1426afe1d: add r8, rcx
    r8 = t161;

    // 0x1426afe20: imul rdx, rsi
    rdx = t162;

    // 0x1426afe2e: add rcx, r8
    rcx = t163;

    // 0x1426afe31: mov rsi, r15
    rsi = v11037;

    // 0x1426afe34: imul rsi, r10
    rsi = t164;

    // 0x1426afe38: add rcx, rdx
    rcx = t165;

    // 0x1426afe3b: add rsi, rdx
    rsi = t166;

    // 0x1426afe42: add rax, rcx
    rax = v11057;

    // 0x1426afe45: sub rsi, rcx
    rsi = v11233;

    // 0x1426afe48: or rdi, qword ptr [rbp - 0x10]
    rdi = v8774;

    // 0x1426afe50: add rsi, rax
    rsi = v11245;

    // 0x1426afe5d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8061;

    // 0x1426afe81: add rdx, rax
    rdx = v11291;

    // 0x1426afe84: sub rsi, rax
    rsi = v11307;

    // 0x1426afe8b: mov rax, qword ptr [rbp - 0xe0]
    rax = v3030;

    // 0x1426afe92: lea r11, [rsi + rax]
    r11 = v11338;

    // 0x1426afe96: mov rax, qword ptr [rbp - 0x70]
    rax = v10177;

    // 0x1426afea2: add rdx, rax
    rdx = v11344;

    // 0x1426afea9: mov rax, qword ptr [rbp - 0x68]
    rax = v6659;

    // 0x1426afead: mov r14, rax
    r14 = v11378;

    // 0x1426afeb0: shr r14, 0x3a
    r14 = t167;

    // 0x1426afeb4: mov r8, qword ptr [rbp - 0x198]
    r8 = v6454;

    // 0x1426afebb: mov rcx, r8
    rcx = v11389;

    // 0x1426afebe: shr rcx, 0x3a
    rcx = t168;

    // 0x1426afec6: mov rdx, rax
    rdx = v11378;

    // 0x1426afec9: shr rdx, 0x1d
    rdx = t169;

    // 0x1426afecd: mov r12, r8
    r12 = v11389;

    // 0x1426afed0: shr r12, 0x1d
    r12 = t170;

    // 0x1426afed4: mov ecx, r8d
    rcx = t171;

    // 0x1426afed7: neg ecx
    rcx = t172;

    // 0x1426afede: and ecx, esi
    rcx = t173;

    // 0x1426afee0: sub eax, r8d
    rax = t174;

    // 0x1426afee3: mov r10d, eax
    r10 = t174;

    // 0x1426afee6: and r10d, esi
    r10 = t175;

    // 0x1426afeee: seta sil
    rsi = t176;

    // 0x1426afefc: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v7539;

    // 0x1426aff03: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7665;

    // 0x1426aff12: setne bl
    rbx = t177;

    // 0x1426aff15: lea ecx, [r12 + rbx]
    rcx = t178;

    // 0x1426aff19: mov edi, edx
    rdi = t179;

    // 0x1426aff1b: sub edi, ecx
    rdi = t180;

    // 0x1426aff1d: neg ecx
    rcx = t181;

    // 0x1426aff25: and ecx, r15d
    rcx = t182;

    // 0x1426aff28: add edi, esi
    rdi = t183;

    // 0x1426aff2a: mov r13d, edi
    r13 = t183;

    // 0x1426aff2d: and r13d, r15d
    r13 = t184;

    // 0x1426aff33: seta r13b
    r13 = t185;

    // 0x1426aff37: lea r15d, [rsi + rdx]
    r15 = t186;

    // 0x1426aff42: sete r15b
    r15 = t187;

    // 0x1426aff46: and sil, r15b
    rsi = t188;

    // 0x1426aff49: or sil, r13b
    rsi = t189;

    // 0x1426aff4e: setne cl
    rcx = t190;

    // 0x1426aff51: sete r15b
    r15 = t191;

    // 0x1426aff55: and bl, r15b
    rbx = t192;

    // 0x1426aff58: or bl, cl
    rbx = t193;

    // 0x1426aff5a: mov r13, qword ptr [rbp - 0x30]
    r13 = v11393;

    // 0x1426aff5e: add bl, r13b
    rbx = t194;

    // 0x1426aff61: add sil, r14b
    rsi = t195;

    // 0x1426aff64: sub sil, bl
    rsi = t196;

    // 0x1426aff6c: add eax, ecx
    rax = t197;

    // 0x1426aff74: and eax, r15d
    rax = t198;

    // 0x1426aff7b: setb bl
    rbx = t199;

    // 0x1426aff7e: lea eax, [rdi + rbx]
    rax = t200;

    // 0x1426aff86: sete al
    rax = t201;

    // 0x1426aff89: mov ecx, ebx
    rcx = t202;

    // 0x1426aff8b: and cl, al
    rcx = t203;

    // 0x1426aff8d: lea eax, [rbx + rdi]
    rax = t204;

    // 0x1426aff90: add eax, 0xb
    rax = t205;

    // 0x1426aff93: and eax, r15d
    rax = t206;

    // 0x1426aff99: setb bl
    rbx = t207;

    // 0x1426aff9c: or bl, cl
    rbx = t208;

    // 0x1426aff9e: add bl, sil
    rbx = t209;

    // 0x1426affa1: and bl, 0x20
    rbx = t210;

    // 0x1426affa4: shr bl, 5
    rbx = t211;

    // 0x1426affa7: mov rax, qword ptr [rbp - 0x68]
    rax = v6659;

    // 0x1426affab: sub r8d, eax
    r8 = t212;

    // 0x1426affae: neg eax
    rax = t213;

    // 0x1426affb5: and eax, ecx
    rax = t214;

    // 0x1426affb7: and r8d, ecx
    r8 = t215;

    // 0x1426affbf: mov r8, rax
    r8 = v11802;

    // 0x1426affc2: seta cl
    rcx = t216;

    // 0x1426affc5: add r12d, ecx
    r12 = t217;

    // 0x1426affcf: sete al
    rax = t218;

    // 0x1426affd2: and cl, al
    rcx = t219;

    // 0x1426affd9: setne al
    rax = t220;

    // 0x1426affdc: sub r12d, edx
    r12 = t221;

    // 0x1426affdf: sub r12d, eax
    r12 = t222;

    // 0x1426affe2: and r12d, r15d
    r12 = t223;

    // 0x1426affe5: add edx, eax
    rdx = t224;

    // 0x1426affe7: neg edx
    rdx = t225;

    // 0x1426affe9: and edx, r15d
    rdx = t226;

    // 0x1426affef: seta r12b
    r12 = t227;

    // 0x1426afff3: or r12b, cl
    r12 = t228;

    // 0x1426afff8: setne cl
    rcx = t229;

    // 0x1426afffb: sete dl
    rdx = t230;

    // 0x1426afffe: and al, dl
    rax = t231;

    // 0x1426b0000: or al, cl
    rax = t232;

    // 0x1426b0002: add al, r14b
    rax = t233;

    // 0x1426b0005: shl rdi, 0x1d
    rdi = t234;

    // 0x1426b0009: or r10, rdi
    r10 = t235;

    // 0x1426b0016: and r10, rcx
    r10 = t236;

    // 0x1426b0019: movzx ecx, sil
    rcx = t237;

    // 0x1426b001d: shl rcx, 0x3a
    rcx = t238;

    // 0x1426b0021: or r10, rcx
    r10 = t239;

    // 0x1426b002e: mov rdi, r10
    rdi = v12013;

    // 0x1426b0031: xor rdi, rsi
    rdi = t240;

    // 0x1426b0034: imul rdi, rsi
    rdi = t241;

    // 0x1426b0038: mov rcx, rdi
    rcx = v12031;

    // 0x1426b003b: shr rcx, 0x3c
    rcx = t242;

    // 0x1426b003f: mov rdx, rdi
    rdx = v12031;

    // 0x1426b0042: shr rdx, 0x20
    rdx = t243;

    // 0x1426b0046: shr rdx, cl
    rdx = t244;

    // 0x1426b0049: add r12b, r13b
    r12 = t245;

    // 0x1426b004c: sub r12b, al
    r12 = t246;

    // 0x1426b004f: xor rdx, rdi
    rdx = t247;

    // 0x1426b0052: imul rdx, rsi
    rdx = t248;

    // 0x1426b0060: mov rdi, r10
    rdi = v12013;

    // 0x1426b0063: xor rdi, rsi
    rdi = t249;

    // 0x1426b0066: imul rdi, rsi
    rdi = t250;

    // 0x1426b006a: mov rcx, rdi
    rcx = v12098;

    // 0x1426b006d: shr rcx, 0x3c
    rcx = t251;

    // 0x1426b0071: mov rax, rdi
    rax = v12098;

    // 0x1426b0074: shr rax, 0x20
    rax = t252;

    // 0x1426b0078: shr rax, cl
    rax = t253;

    // 0x1426b007b: xor rax, rdi
    rax = t254;

    // 0x1426b007e: imul rax, rsi
    rax = t255;

    // 0x1426b0082: xor rdx, rax
    rdx = t256;

    // 0x1426b008f: mov r8, r10
    r8 = v12013;

    // 0x1426b0092: xor r8, rdi
    r8 = t257;

    // 0x1426b0095: imul r8, rdi
    r8 = t258;

    // 0x1426b0099: mov rcx, r8
    rcx = v12156;

    // 0x1426b009c: shr rcx, 0x3c
    rcx = t259;

    // 0x1426b00a0: mov rsi, r8
    rsi = v12156;

    // 0x1426b00a3: shr rsi, 0x20
    rsi = t260;

    // 0x1426b00a7: shr rsi, cl
    rsi = t261;

    // 0x1426b00b4: xor r15, rdx
    r15 = t262;

    // 0x1426b00b7: xor rsi, r8
    rsi = t263;

    // 0x1426b00ba: imul rsi, rdi
    rsi = t264;

    // 0x1426b00be: xor rsi, rax
    rsi = t265;

    // 0x1426b00cb: xor r10, rdx
    r10 = t266;

    // 0x1426b00ce: imul r10, rdx
    r10 = t267;

    // 0x1426b00d2: mov rcx, r10
    rcx = v12221;

    // 0x1426b00d5: shr rcx, 0x3c
    rcx = t268;

    // 0x1426b00d9: mov rdi, r10
    rdi = v12221;

    // 0x1426b00dc: shr rdi, 0x20
    rdi = t269;

    // 0x1426b00e0: shr rdi, cl
    rdi = t270;

    // 0x1426b00ed: xor rcx, rsi
    rcx = t271;

    // 0x1426b00f0: or rcx, r15
    rcx = t272;

    // 0x1426b00f3: xor rdi, r10
    rdi = t273;

    // 0x1426b00f6: imul rdi, rdx
    rdi = t274;

    // 0x1426b00fa: xor rdi, rax
    rdi = t275;

    // 0x1426b0107: xor rax, rdi
    rax = t276;

    // 0x1426b010a: and r12b, 0x20
    r12 = t277;

    // 0x1426b010e: shr r12b, 5
    r12 = t278;

    // 0x1426b0112: mov edx, ebx
    rdx = t279;

    // 0x1426b0114: and dl, r12b
    rdx = t280;

    // 0x1426b0119: or rax, rcx
    rax = t281;

    // 0x1426b011c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2673;

    // 0x1426b0123: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8855;

    // 0x1426b012a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9366;

    // 0x1426b0135: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10098;

    // 0x1426b0140: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10223;

    // 0x1426b014b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10391;

    // 0x1426b0159: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10582;

    // 0x1426b016e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11272;

    // 0x1426b017c: setne al
    rax = t282;

    // 0x1426b017f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3030;

    // 0x1426b0186: and rcx, 0xffffffffffffff00
    rcx = t283;

    // 0x1426b018d: add rcx, qword ptr [rbp - 0x38]
    rcx = v12439;

    // 0x1426b019b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11344;

    // 0x1426b019f: sub rcx, rdx
    rcx = v12446;

    // 0x1426b01a2: movzx eax, r12b
    rax = t284;

    // 0x1426b01a6: add rcx, rax
    rcx = t285;

    // 0x1426b01a9: sub r11, rdx
    r11 = v11340;

    // 0x1426b01ac: mov r15, qword ptr [rbp - 0x10]
    r15 = v8774;

    // 0x1426b01b4: mov rax, qword ptr [rbp - 0x28]
    rax = v11359;

    // 0x1426b01b8: add rax, rcx
    rax = v12509;

    // 0x1426b01bb: sub r11, rcx
    r11 = v12499;

    // 0x1426b01c3: add r11, rax
    r11 = v12515;

    // 0x1426b01d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2859;

    // 0x1426b0205: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3043;

    // 0x1426b020c: xor rax, r12
    rax = t286;

    // 0x1426b020f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3056;

    // 0x1426b0216: sub rcx, rax
    rcx = t287;

    // 0x1426b0219: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8891;

    // 0x1426b0224: mov r8, rcx
    r8 = v12605;

    // 0x1426b0227: add rax, rdx
    rax = v12596;

    // 0x1426b022a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2857;

    // 0x1426b0231: sub rcx, rax
    rcx = t288;

    // 0x1426b0234: add rsi, rcx
    rsi = t289;

    // 0x1426b0237: mov r10, qword ptr [rbp - 0x50]
    r10 = v8661;

    // 0x1426b023f: add rdx, rsi
    rdx = v12649;

    // 0x1426b0242: mov r9, rsi
    r9 = v12649;

    // 0x1426b0249: sub r8, rdx
    r8 = v12619;

    // 0x1426b024c: mov rbx, r8
    rbx = v12674;

    // 0x1426b026d: mov r8, qword ptr [rbp - 0x78]
    r8 = v8061;

    // 0x1426b0275: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2947;

    // 0x1426b027c: add rdx, rdi
    rdx = v12712;

    // 0x1426b027f: sub rdi, rax
    rdi = t290;

    // 0x1426b0282: add rdi, rsi
    rdi = t291;

    // 0x1426b0285: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8635;

    // 0x1426b028d: sub rdi, r9
    rdi = v12730;

    // 0x1426b0290: sub rdi, rbx
    rdi = v12744;

    // 0x1426b029d: add r14, rdi
    r14 = t292;

    // 0x1426b02b8: add rsi, rdi
    rsi = v12776;

    // 0x1426b02c0: sub rdi, rsi
    rdi = v12772;

    // 0x1426b02cd: add r8, rdi
    r8 = v12798;

    // 0x1426b02d5: sub rdi, r8
    rdi = v12790;

    // 0x1426b02e2: add r9, rdi
    r9 = v12820;

    // 0x1426b02ed: sub rdi, r9
    rdi = v12812;

    // 0x1426b02fa: add r10, rdi
    r10 = v12846;

    // 0x1426b0301: sub rdi, r10
    rdi = v12838;

    // 0x1426b030e: add r11, rdi
    r11 = v12868;

    // 0x1426b0315: mov rcx, r12
    rcx = v12594;

    // 0x1426b032a: add r12, rcx
    r12 = v12882;

    // 0x1426b0337: imul r13, rcx
    r13 = t293;

    // 0x1426b0349: add rcx, r13
    rcx = v12904;

    // 0x1426b034c: mov r15, qword ptr [rbp - 0x18]
    r15 = v8721;

    // 0x1426b0354: add rcx, r12
    rcx = v12894;

    // 0x1426b0357: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1426b0366: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12649;

    // 0x1426b036a: add rax, rcx
    rax = v12621;

    // 0x1426b036d: add rax, rbx
    rax = v12951;

    // 0x1426b0370: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12674;

    // 0x1426b0377: sub rcx, rbx
    rcx = v12967;

    // 0x1426b037a: add rax, r14
    rax = v12959;

    // 0x1426b037d: sub rcx, r14
    rcx = v12969;

    // 0x1426b0384: add rcx, rax
    rcx = v12977;

    // 0x1426b0399: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7924;

    // 0x1426b03a8: add rax, rcx
    rax = v13018;

    // 0x1426b03ab: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8491;

    // 0x1426b03c7: add rcx, rax
    rcx = v13032;

    // 0x1426b03ca: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8613;

    // 0x1426b03e6: add rax, rcx
    rax = v13064;

    // 0x1426b040e: add rbx, rcx
    rbx = v13124;

    // 0x1426b0419: sub rdi, r11
    rdi = v12860;

    // 0x1426b0426: add rax, rdi
    rax = v13163;

    // 0x1426b042d: add rdx, rsi
    rdx = v12714;

    // 0x1426b0430: add rdx, r8
    rdx = v13177;

    // 0x1426b0433: add rdx, r9
    rdx = v13185;

    // 0x1426b0436: add rdx, r10
    rdx = v13193;

    // 0x1426b0439: add rdx, r11
    rdx = v13201;

    // 0x1426b043c: add rdx, rax
    rdx = v13209;

    // 0x1426b0457: pop rbp
    rbp = v2057;

    // 0x1403a90ec: mov rsp, r12
    rsp = v12936;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12346;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12359;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12372;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12385;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12398;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11025;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12422;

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
    rbx = v12535;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12928;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12997;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v13269;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v13325;

    // 0x140023674: imul r9, r8
    r9 = t294;

    // 0x140023678: mov r10, r9
    r10 = v13385;

    // 0x14002367b: shr r10, 0x20
    r10 = t295;

    // 0x14002367f: mov rcx, r9
    rcx = v13385;

    // 0x140023682: shr rcx, 0x3c
    rcx = t296;

    // 0x140023686: shr r10, cl
    r10 = t297;

    // 0x140023689: xor r10, r9
    r10 = t298;

    // 0x14002368c: imul r10, r8
    r10 = t299;

    // 0x140023690: xor r10, rdx
    r10 = t300;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t301;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t302;

    // 0x1400236b7: xor rcx, rdx
    rcx = t303;

    // 0x1400236ba: xor rcx, rax
    rcx = t304;

    // 0x1400236c7: imul rax, r10
    rax = t305;

    // 0x1400236d2: sub rdx, rax
    rdx = t306;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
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
    *(uint8_t*)0x7fff001fee77 = t314;
    *(uint8_t*)0x7fff001fee76 = t315;
    *(uint8_t*)0x7fff001fee75 = t316;
    *(uint8_t*)0x7fff001fee74 = t317;
    *(uint8_t*)0x7fff001fee73 = t318;
    *(uint8_t*)0x7fff001fee72 = t319;
    *(uint8_t*)0x7fff001fee71 = t320;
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
    *(uint8_t*)0x7fff001fee97 = t321;
    *(uint8_t*)0x7fff001fee96 = t322;
    *(uint8_t*)0x7fff001fee95 = t323;
    *(uint8_t*)0x7fff001fee94 = t324;
    *(uint8_t*)0x7fff001fee93 = t325;
    *(uint8_t*)0x7fff001fee92 = t326;
    *(uint8_t*)0x7fff001fee91 = t327;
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
    *(uint8_t*)0x7fff001feecf = t328;
    *(uint8_t*)0x7fff001feece = t329;
    *(uint8_t*)0x7fff001feecd = t330;
    *(uint8_t*)0x7fff001feecc = t331;
    *(uint8_t*)0x7fff001feecb = t332;
    *(uint8_t*)0x7fff001feeca = t333;
    *(uint8_t*)0x7fff001feec9 = t334;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001fef2f = t342;
    *(uint8_t*)0x7fff001fef2e = t343;
    *(uint8_t*)0x7fff001fef2d = t344;
    *(uint8_t*)0x7fff001fef2c = t345;
    *(uint8_t*)0x7fff001fef2b = t346;
    *(uint8_t*)0x7fff001fef2a = t347;
    *(uint8_t*)0x7fff001fef29 = t348;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t349;
    *(uint8_t*)0x7fff001fef3e = t350;
    *(uint8_t*)0x7fff001fef3d = t351;
    *(uint8_t*)0x7fff001fef3c = t352;
    *(uint8_t*)0x7fff001fef3b = t353;
    *(uint8_t*)0x7fff001fef3a = t354;
    *(uint8_t*)0x7fff001fef39 = t355;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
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
    *(uint8_t*)0x7fff001fef67 = t363;
    *(uint8_t*)0x7fff001fef66 = t364;
    *(uint8_t*)0x7fff001fef65 = t365;
    *(uint8_t*)0x7fff001fef64 = t366;
    *(uint8_t*)0x7fff001fef63 = t367;
    *(uint8_t*)0x7fff001fef62 = t368;
    *(uint8_t*)0x7fff001fef61 = t369;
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
    *(uint8_t*)0x7fff001fef97 = t370;
    *(uint8_t*)0x7fff001fef96 = t371;
    *(uint8_t*)0x7fff001fef95 = t372;
    *(uint8_t*)0x7fff001fef94 = t373;
    *(uint8_t*)0x7fff001fef93 = t374;
    *(uint8_t*)0x7fff001fef92 = t375;
    *(uint8_t*)0x7fff001fef91 = t376;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t377;
    *(uint8_t*)0x7fff001fef9e = t378;
    *(uint8_t*)0x7fff001fef9d = t379;
    *(uint8_t*)0x7fff001fef9c = t380;
    *(uint8_t*)0x7fff001fef9b = t381;
    *(uint8_t*)0x7fff001fef9a = t382;
    *(uint8_t*)0x7fff001fef99 = t383;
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
    *(uint8_t*)0x7fff001fefb7 = t384;
    *(uint8_t*)0x7fff001fefb6 = t385;
    *(uint8_t*)0x7fff001fefb5 = t386;
    *(uint8_t*)0x7fff001fefb4 = t387;
    *(uint8_t*)0x7fff001fefb3 = t388;
    *(uint8_t*)0x7fff001fefb2 = t389;
    *(uint8_t*)0x7fff001fefb1 = t390;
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

    // 0x14045efb3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e06b83: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e06b94: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426ae2c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t363;
    *(uint8_t*)0x7fff001fee36 = t364;
    *(uint8_t*)0x7fff001fee35 = t365;
    *(uint8_t*)0x7fff001fee34 = t366;
    *(uint8_t*)0x7fff001fee33 = t367;
    *(uint8_t*)0x7fff001fee32 = t368;
    *(uint8_t*)0x7fff001fee31 = t369;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426ae2d3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x95;
    *(uint8_t*)0x7fff001fecfe = 0xdb;
    *(uint8_t*)0x7fff001fecfd = 0x3d;
    *(uint8_t*)0x7fff001fecfc = 0x51;
    *(uint8_t*)0x7fff001fecfb = 0xfd;
    *(uint8_t*)0x7fff001fecfa = 0x32;
    *(uint8_t*)0x7fff001fecf9 = 0x80;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1426ae2df: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t391;
    *(uint8_t*)0x7fff001fedc6 = t392;
    *(uint8_t*)0x7fff001fedc5 = t393;
    *(uint8_t*)0x7fff001fedc4 = t394;
    *(uint8_t*)0x7fff001fedc3 = t395;
    *(uint8_t*)0x7fff001fedc2 = t396;
    *(uint8_t*)0x7fff001fedc1 = t397;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1426ae2e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t398;
    *(uint8_t*)0x7fff001fed4e = t399;
    *(uint8_t*)0x7fff001fed4d = t400;
    *(uint8_t*)0x7fff001fed4c = t401;
    *(uint8_t*)0x7fff001fed4b = t402;
    *(uint8_t*)0x7fff001fed4a = t403;
    *(uint8_t*)0x7fff001fed49 = t404;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x1426ae2f4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1426ae303: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t405;
    *(uint8_t*)0x7fff001fec96 = t406;
    *(uint8_t*)0x7fff001fec95 = t407;
    *(uint8_t*)0x7fff001fec94 = t408;
    *(uint8_t*)0x7fff001fec93 = t409;
    *(uint8_t*)0x7fff001fec92 = t410;
    *(uint8_t*)0x7fff001fec91 = t411;
    *(uint64_t*)0x7fff001fec90 = v2844;

    // 0x1426ae326: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8ea19bc064f4c058;

    // 0x1426ae32f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x1426ae340: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2857;

    // 0x1426ae372: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2947;

    // 0x1426ae385: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t412;
    *(uint8_t*)0x7fff001fed46 = t413;
    *(uint8_t*)0x7fff001fed45 = t414;
    *(uint8_t*)0x7fff001fed44 = t415;
    *(uint8_t*)0x7fff001fed43 = t416;
    *(uint8_t*)0x7fff001fed42 = t417;
    *(uint8_t*)0x7fff001fed41 = t418;
    *(uint64_t*)0x7fff001fed40 = v2964;

    // 0x1426ae394: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2977;

    // 0x1426ae3a0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x1426ae3af: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t426;
    *(uint8_t*)0x7fff001fedfe = t427;
    *(uint8_t*)0x7fff001fedfd = t428;
    *(uint8_t*)0x7fff001fedfc = t429;
    *(uint8_t*)0x7fff001fedfb = t430;
    *(uint8_t*)0x7fff001fedfa = t431;
    *(uint8_t*)0x7fff001fedf9 = t432;
    *(uint64_t*)0x7fff001fedf8 = v3003;

    // 0x1426ae3b3: movzx eax, byte ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t433;

    // 0x1426ae3bc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v3017;

    // 0x1426ae3c8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t441;
    *(uint8_t*)0x7fff001fed56 = t442;
    *(uint8_t*)0x7fff001fed55 = t443;
    *(uint8_t*)0x7fff001fed54 = t444;
    *(uint8_t*)0x7fff001fed53 = t445;
    *(uint8_t*)0x7fff001fed52 = t446;
    *(uint8_t*)0x7fff001fed51 = t447;
    *(uint64_t*)0x7fff001fed50 = v3030;

    // 0x1426ae3d7: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t448;
    *(uint8_t*)0x7fff001fec8e = t449;
    *(uint8_t*)0x7fff001fec8d = t450;
    *(uint8_t*)0x7fff001fec8c = t451;
    *(uint8_t*)0x7fff001fec8b = t452;
    *(uint8_t*)0x7fff001fec8a = t453;
    *(uint8_t*)0x7fff001fec89 = t454;
    *(uint64_t*)0x7fff001fec88 = v3043;

    // 0x1426ae3e6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t455;
    *(uint8_t*)0x7fff001fed36 = t456;
    *(uint8_t*)0x7fff001fed35 = t457;
    *(uint8_t*)0x7fff001fed34 = t458;
    *(uint8_t*)0x7fff001fed33 = t459;
    *(uint8_t*)0x7fff001fed32 = t460;
    *(uint8_t*)0x7fff001fed31 = t461;
    *(uint64_t*)0x7fff001fed30 = v3056;

    // 0x1426ae3fe: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x1b;
    *(uint8_t*)0x7fff001fedb6 = 0xdf;
    *(uint8_t*)0x7fff001fedb5 = 0x56;
    *(uint8_t*)0x7fff001fedb4 = 0x49;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0x6e;
    *(uint8_t*)0x7fff001fedb1 = 0x5;
    *(uint64_t*)0x7fff001fedb0 = v2859;

    // 0x1426ae40f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3093;

    // 0x1426ae505: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae51b: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x1426ae530: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3403;

    // 0x1426ae64d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae75d: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4032;

    // 0x1426ae764: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4053;

    // 0x1426ae78d: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1426ae7b5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae7cf: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t462;
    *(uint8_t*)0x7fff001fedee = t463;
    *(uint8_t*)0x7fff001feded = t464;
    *(uint8_t*)0x7fff001fedec = t465;
    *(uint8_t*)0x7fff001fedeb = t466;
    *(uint8_t*)0x7fff001fedea = t467;
    *(uint8_t*)0x7fff001fede9 = t468;
    *(uint64_t*)0x7fff001fede8 = v4202;

    // 0x1426ae7d9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t469;
    *(uint8_t*)0x7fff001fedde = t470;
    *(uint8_t*)0x7fff001feddd = t471;
    *(uint8_t*)0x7fff001feddc = t472;
    *(uint8_t*)0x7fff001feddb = t473;
    *(uint8_t*)0x7fff001fedda = t474;
    *(uint8_t*)0x7fff001fedd9 = t475;
    *(uint64_t*)0x7fff001fedd8 = v4228;

    // 0x1426ae8d6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae8ef: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t476;
    *(uint8_t*)0x7fff001fee16 = t477;
    *(uint8_t*)0x7fff001fee15 = t478;
    *(uint8_t*)0x7fff001fee14 = t479;
    *(uint8_t*)0x7fff001fee13 = t480;
    *(uint8_t*)0x7fff001fee12 = t481;
    *(uint8_t*)0x7fff001fee11 = t482;
    *(uint64_t*)0x7fff001fee10 = v4049;

    // 0x1426ae8fa: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t483;
    *(uint8_t*)0x7fff001fee06 = t484;
    *(uint8_t*)0x7fff001fee05 = t485;
    *(uint8_t*)0x7fff001fee04 = t486;
    *(uint8_t*)0x7fff001fee03 = t487;
    *(uint8_t*)0x7fff001fee02 = t488;
    *(uint8_t*)0x7fff001fee01 = t489;
    *(uint64_t*)0x7fff001fee00 = v4022;

    // 0x1426aea1b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aea4c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xab1f6c2c1f68b545;

    // 0x1426aea63: cmp r12, rax
    *(bytes<0>*)<sym> = 0xab1f6c2c1f68b546;

    // 0x1426aea6a: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v5007;

    // 0x1426aeb66: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5269;

    // 0x1426aebaa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aed81: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5384;

    // 0x1426aedc9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5962;

    // 0x1426aedd1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5977;

    // 0x1426aedd9: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5992;

    // 0x1426aedf7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xff138a432d8d3f63;

    // 0x1426aedfa: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1426aee0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xff138a432d8d3f64;

    // 0x1426aee19: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6053;

    // 0x1426aee28: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v6070;

    // 0x1426aeee3: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6209;

    // 0x1426aef15: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v6326;

    // 0x1426aef1f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6317;

    // 0x1426aef6f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aef7d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6454;

    // 0x1426aef84: mov qword ptr [r10 + rcx], rax
    *(uint64_t*)0x7fff001feda8 = v6454;

    // 0x1426aefc4: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6484;

    // 0x1426af02e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6659;

    // 0x1426af036: movzx eax, word ptr [rax + r14]
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1426af03b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = v6474;
    *(uint64_t*)0x7fff001fedf8 = v6676;

    // 0x1426af047: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6691;

    // 0x1426af105: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v6879;

    // 0x1426af120: shr r10d, cl
    *(bytes<0>*)<sym> = t498;

    // 0x1426af123: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t499;
    *(uint8_t*)0x7fff001fedfe = t500;
    *(uint8_t*)0x7fff001fedfd = t501;
    *(uint8_t*)0x7fff001fedfc = t502;
    *(uint8_t*)0x7fff001fedfb = t503;
    *(uint8_t*)0x7fff001fedfa = t504;
    *(uint8_t*)0x7fff001fedf9 = t505;
    *(uint64_t*)0x7fff001fedf8 = v6924;

    // 0x1426af15e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7001;

    // 0x1426af168: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xec;
    *(uint64_t*)0x7fff001fecc0 = v7016;

    // 0x1426af172: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6706;

    // 0x1426af19d: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1426af1a5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af1aa: mov dword ptr [rbp - 0x104], edx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1426af1b0: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af1bc: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1426af1c2: mov qword ptr [rdi + r15], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6954;

    // 0x1426af1c8: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x1426af1db: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1426af1e6: cmp r14w, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af1ee: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1426af1f6: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1426af204: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7276;

    // 0x1426af244: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x8e;
    *(uint8_t*)0x7fff001fecce = 0x20;
    *(uint8_t*)0x7fff001feccd = 0x99;
    *(uint8_t*)0x7fff001feccc = 0x5d;
    *(uint8_t*)0x7fff001feccb = 0x50;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0x8c;
    *(uint64_t*)0x7fff001fecc8 = v7357;

    // 0x1426af2e3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x68;
    *(uint8_t*)0x7fff001fed76 = 0x2d;
    *(uint8_t*)0x7fff001fed75 = 0x36;
    *(uint8_t*)0x7fff001fed74 = 0x45;
    *(uint8_t*)0x7fff001fed73 = 0x55;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0x42;
    *(uint64_t*)0x7fff001fed70 = v7539;

    // 0x1426af359: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x2;
    *(uint8_t*)0x7fff001fed79 = 0x36;
    *(uint64_t*)0x7fff001fed78 = v7665;

    // 0x1426af43a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x96;
    *(uint8_t*)0x7fff001fed5e = 0xa5;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0x96;
    *(uint8_t*)0x7fff001fed5b = 0x6b;
    *(uint8_t*)0x7fff001fed5a = 0x8;
    *(uint8_t*)0x7fff001fed59 = 0x2e;
    *(uint64_t*)0x7fff001fed58 = v7924;

    // 0x1426af453: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xa7;
    *(uint8_t*)0x7fff001fecae = 0xfe;
    *(uint8_t*)0x7fff001fecad = 0xf6;
    *(uint8_t*)0x7fff001fecac = 0xde;
    *(uint8_t*)0x7fff001fecab = 0xf7;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xf5;
    *(uint64_t*)0x7fff001feca8 = v7959;

    // 0x1426af49a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x93;
    *(uint8_t*)0x7fff001fecb6 = 0x7f;
    *(uint8_t*)0x7fff001fecb5 = 0x93;
    *(uint8_t*)0x7fff001fecb4 = 0xe8;
    *(uint8_t*)0x7fff001fecb3 = 0xb9;
    *(uint8_t*)0x7fff001fecb2 = 0xb8;
    *(uint8_t*)0x7fff001fecb1 = 0xe2;
    *(uint64_t*)0x7fff001fecb0 = v8039;

    // 0x1426af520: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x62;
    *(uint8_t*)0x7fff001fecd6 = 0xe0;
    *(uint8_t*)0x7fff001fecd5 = 0xcf;
    *(uint8_t*)0x7fff001fecd4 = 0x4e;
    *(uint8_t*)0x7fff001fecd3 = 0x2e;
    *(uint8_t*)0x7fff001fecd2 = 0xbd;
    *(uint8_t*)0x7fff001fecd1 = 0x4a;
    *(uint64_t*)0x7fff001fecd0 = v8181;

    // 0x1426af563: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xa2;
    *(uint8_t*)0x7fff001fecde = 0x57;
    *(uint8_t*)0x7fff001fecdd = 0x5f;
    *(uint8_t*)0x7fff001fecdc = 0x64;
    *(uint8_t*)0x7fff001fecdb = 0xb1;
    *(uint8_t*)0x7fff001fecda = 0xc8;
    *(uint8_t*)0x7fff001fecd9 = 0x58;
    *(uint64_t*)0x7fff001fecd8 = v8261;

    // 0x1426af5a6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x2e;
    *(uint8_t*)0x7fff001fece6 = 0x79;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x6b;
    *(uint8_t*)0x7fff001fece3 = 0xe3;
    *(uint8_t*)0x7fff001fece2 = 0xbb;
    *(uint8_t*)0x7fff001fece1 = 0x2a;
    *(uint64_t*)0x7fff001fece0 = v8339;

    // 0x1426af5b1: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8061;

    // 0x1426af5d0: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8376;

    // 0x1426af614: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0xa6;
    *(uint8_t*)0x7fff001fed65 = 0x58;
    *(uint8_t*)0x7fff001fed64 = 0x52;
    *(uint8_t*)0x7fff001fed63 = 0xc8;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0x42;
    *(uint64_t*)0x7fff001fed60 = v8491;

    // 0x1426af638: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8473;

    // 0x1426af673: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x20;
    *(uint8_t*)0x7fff001fed6e = 0xf4;
    *(uint8_t*)0x7fff001fed6d = 0x2c;
    *(uint8_t*)0x7fff001fed6c = 0x8a;
    *(uint8_t*)0x7fff001fed6b = 0xf3;
    *(uint8_t*)0x7fff001fed6a = 0x36;
    *(uint8_t*)0x7fff001fed69 = 0x5f;
    *(uint64_t*)0x7fff001fed68 = v8613;

    // 0x1426af6a2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8661;

    // 0x1426af6cd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8721;

    // 0x1426af6d5: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8635;

    // 0x1426af6f1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8774;

    // 0x1426af72d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x39;
    *(uint8_t*)0x7fff001fedee = 0x4f;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0xc3;
    *(uint8_t*)0x7fff001fedea = 0xa6;
    *(uint8_t*)0x7fff001fede9 = 0x23;
    *(uint64_t*)0x7fff001fede8 = v8855;

    // 0x1426af73e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8891;

    // 0x1426af79f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9017;

    // 0x1426af7b3: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af7bc: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af7fc: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af80a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af814: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af820: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af884: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v9366;

    // 0x1426af897: mov eax, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x1426af89a: and eax, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1426af89c: add eax, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1426af89e: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t509;

    // 0x1426af8a7: and esi, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1426af8a9: neg eax
    *(bytes<0>*)<sym> = t511;

    // 0x1426af8ab: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t512;

    // 0x1426af8af: add ecx, 0xc1b624f
    *(bytes<0>*)<sym> = t513;

    // 0x1426af8b5: and ecx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1426af8c5: and edi, 0x13d03fd0
    *(bytes<0>*)<sym> = t515;

    // 0x1426af8cd: cmp esi, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1426af8d4: cmp ecx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1426af8d9: add r8d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1426af8e2: lea esi, [r8 + r10]
    *(bytes<0>*)<sym> = t519;

    // 0x1426af8e9: sub esi, edi
    *(bytes<0>*)<sym> = t520;

    // 0x1426af8eb: sub esi, edx
    *(bytes<0>*)<sym> = t521;

    // 0x1426af8fb: and r11d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1426af8fe: and ebx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x1426af918: cmp r11d, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x1426af91f: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x1426af930: cmp ebx, r11d
    *(bytes<0>*)<sym> = t526;

    // 0x1426af94d: or edi, edx
    *(bytes<0>*)<sym> = t527;

    // 0x1426af94f: neg edi
    *(bytes<0>*)<sym> = t528;

    // 0x1426af951: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t529;

    // 0x1426af96a: movzx eax, al
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x1426af9b0: mov edx, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x1426af9b3: or edx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1426af9b5: add esi, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x1426af9be: and esi, r14d
    *(bytes<0>*)<sym> = t535;

    // 0x1426af9c1: neg edx
    *(bytes<0>*)<sym> = t536;

    // 0x1426af9c3: add edx, r13d
    *(bytes<0>*)<sym> = t537;

    // 0x1426af9c6: add edx, 0xfffffff
    *(bytes<0>*)<sym> = t538;

    // 0x1426af9cc: and edx, r14d
    *(bytes<0>*)<sym> = t539;

    // 0x1426af9d1: cmp esi, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x1426af9da: cmp edx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1426af9f0: mov word ptr [rsi + r9], r8w
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint16_t*)0x7fff001feda8 = 0x4;

    // 0x1426af9f5: mov esi, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1426af9f7: sub esi, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x1426afa03: mov r8d, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x1426afa06: shr r8d, 0x1d
    *(bytes<0>*)<sym> = t544;

    // 0x1426afa0a: mov r9d, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1426afa0d: add r9d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x1426afa17: cmp esi, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1426afa1e: add r8d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1426afa2e: movzx esi, dil
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x1426afa68: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v10098;

    // 0x1426afabc: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10177;

    // 0x1426afad3: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10223;

    // 0x1426afb57: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v10391;

    // 0x1426afb99: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10454;

    // 0x1426afbf2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t564;
    *(uint8_t*)0x7fff001fed46 = t565;
    *(uint8_t*)0x7fff001fed45 = t566;
    *(uint8_t*)0x7fff001fed44 = t567;
    *(uint8_t*)0x7fff001fed43 = t568;
    *(uint8_t*)0x7fff001fed42 = t569;
    *(uint8_t*)0x7fff001fed41 = t570;
    *(uint64_t*)0x7fff001fed40 = v10582;

    // 0x1426afc84: cmp r14w, word ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afc90: test dword ptr [rbp - 0x114], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afcab: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afcbf: test dword ptr [rbp - 0x110], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afe53: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t571;
    *(uint8_t*)0x7fff001fed3e = t572;
    *(uint8_t*)0x7fff001fed3d = t573;
    *(uint8_t*)0x7fff001fed3c = t574;
    *(uint8_t*)0x7fff001fed3b = t575;
    *(uint8_t*)0x7fff001fed3a = t576;
    *(uint8_t*)0x7fff001fed39 = t577;
    *(uint64_t*)0x7fff001fed38 = v11272;

    // 0x1426afe87: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11319;

    // 0x1426afe9e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11344;

    // 0x1426afea5: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v11359;

    // 0x1426afec2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t578;
    *(uint8_t*)0x7fff001fee06 = t579;
    *(uint8_t*)0x7fff001fee05 = t580;
    *(uint8_t*)0x7fff001fee04 = t581;
    *(uint8_t*)0x7fff001fee03 = t582;
    *(uint8_t*)0x7fff001fee02 = t583;
    *(uint8_t*)0x7fff001fee01 = t584;
    *(uint64_t*)0x7fff001fee00 = v11393;

    // 0x1426afed4: mov ecx, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x1426afed7: neg ecx
    *(bytes<0>*)<sym> = t586;

    // 0x1426afede: and ecx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1426afee0: sub eax, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x1426afee6: and r10d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1426afeeb: cmp ecx, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x1426aff0a: mov qword ptr [rdi + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v11491;

    // 0x1426aff10: test ecx, ecx
    *(bytes<0>*)<sym> = v11443;

    // 0x1426aff15: lea ecx, [r12 + rbx]
    *(bytes<0>*)<sym> = t591;

    // 0x1426aff19: mov edi, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1426aff1b: sub edi, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x1426aff1d: neg ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1426aff25: and ecx, r15d
    *(bytes<0>*)<sym> = t595;

    // 0x1426aff28: add edi, esi
    *(bytes<0>*)<sym> = t596;

    // 0x1426aff2d: and r13d, r15d
    *(bytes<0>*)<sym> = t597;

    // 0x1426aff30: cmp ecx, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x1426aff37: lea r15d, [rsi + rdx]
    *(bytes<0>*)<sym> = t599;

    // 0x1426aff3b: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t600;

    // 0x1426aff4c: test ecx, ecx
    *(bytes<0>*)<sym> = v11546;

    // 0x1426aff6c: add eax, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1426aff74: and eax, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x1426aff79: cmp eax, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1426aff7e: lea eax, [rdi + rbx]
    *(bytes<0>*)<sym> = t604;

    // 0x1426aff81: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t605;

    // 0x1426aff89: mov ecx, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x1426aff8d: lea eax, [rbx + rdi]
    *(bytes<0>*)<sym> = t607;

    // 0x1426aff90: add eax, 0xb
    *(bytes<0>*)<sym> = t608;

    // 0x1426aff93: and eax, r15d
    *(bytes<0>*)<sym> = t609;

    // 0x1426aff96: cmp eax, 0xb
    *(bytes<0>*)<sym> = t610;

    // 0x1426affab: sub r8d, eax
    *(bytes<0>*)<sym> = t611;

    // 0x1426affae: neg eax
    *(bytes<0>*)<sym> = t612;

    // 0x1426affb5: and eax, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1426affb7: and r8d, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x1426affbc: cmp eax, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x1426affc5: add r12d, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1426affc8: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t617;

    // 0x1426affd6: test r8d, r8d
    *(bytes<0>*)<sym> = v11801;

    // 0x1426affdc: sub r12d, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1426affdf: sub r12d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1426affe2: and r12d, r15d
    *(bytes<0>*)<sym> = t620;

    // 0x1426affe5: add edx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x1426affe7: neg edx
    *(bytes<0>*)<sym> = t622;

    // 0x1426affe9: and edx, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x1426affec: cmp edx, r12d
    *(bytes<0>*)<sym> = t624;

    // 0x1426afff6: test edx, edx
    *(bytes<0>*)<sym> = v11921;

    // 0x1426b0019: movzx ecx, sil
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x1426b0112: mov edx, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x1426b0127: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x4f;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0x6b;
    *(uint8_t*)0x7fff001fee43 = 0xc3;
    *(uint8_t*)0x7fff001fee42 = 0xa6;
    *(uint8_t*)0x7fff001fee41 = 0x23;
    *(uint64_t*)0x7fff001fee40 = v12333;

    // 0x1426b0131: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v12346;

    // 0x1426b013c: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t628;
    *(uint8_t*)0x7fff001fee76 = t629;
    *(uint8_t*)0x7fff001fee75 = t630;
    *(uint8_t*)0x7fff001fee74 = t631;
    *(uint8_t*)0x7fff001fee73 = t632;
    *(uint8_t*)0x7fff001fee72 = t633;
    *(uint8_t*)0x7fff001fee71 = t634;
    *(uint64_t*)0x7fff001fee70 = v12359;

    // 0x1426b0147: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12372;

    // 0x1426b0152: mov qword ptr [rsi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t635;
    *(uint8_t*)0x7fff001feece = t636;
    *(uint8_t*)0x7fff001feecd = t637;
    *(uint8_t*)0x7fff001feecc = t638;
    *(uint8_t*)0x7fff001feecb = t639;
    *(uint8_t*)0x7fff001feeca = t640;
    *(uint8_t*)0x7fff001feec9 = t641;
    *(uint64_t*)0x7fff001feec8 = v12385;

    // 0x1426b0160: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t642;
    *(uint8_t*)0x7fff001fef2e = t643;
    *(uint8_t*)0x7fff001fef2d = t644;
    *(uint8_t*)0x7fff001fef2c = t645;
    *(uint8_t*)0x7fff001fef2b = t646;
    *(uint8_t*)0x7fff001fef2a = t647;
    *(uint8_t*)0x7fff001fef29 = t648;
    *(uint64_t*)0x7fff001fef28 = v12398;

    // 0x1426b0167: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11025;

    // 0x1426b0175: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t649;
    *(uint8_t*)0x7fff001fef3e = t650;
    *(uint8_t*)0x7fff001fef3d = t651;
    *(uint8_t*)0x7fff001fef3c = t652;
    *(uint8_t*)0x7fff001fef3b = t653;
    *(uint8_t*)0x7fff001fef3a = t654;
    *(uint8_t*)0x7fff001fef39 = t655;
    *(uint64_t*)0x7fff001fef38 = v12422;

    // 0x1426b01a2: movzx eax, r12b
    *(bytes<0>*)<sym> = t656;

    // 0x1426b01c6: mov qword ptr [rsi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12535;

    // 0x1426b0245: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12649;

    // 0x1426b024f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t657;
    *(uint8_t*)0x7fff001fed36 = t658;
    *(uint8_t*)0x7fff001fed35 = t659;
    *(uint8_t*)0x7fff001fed34 = t660;
    *(uint8_t*)0x7fff001fed33 = t661;
    *(uint8_t*)0x7fff001fed32 = t662;
    *(uint8_t*)0x7fff001fed31 = t663;
    *(uint64_t*)0x7fff001fed30 = v12674;

    // 0x1426b035e: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t664;
    *(uint8_t*)0x7fff001fef9e = t665;
    *(uint8_t*)0x7fff001fef9d = t666;
    *(uint8_t*)0x7fff001fef9c = t667;
    *(uint8_t*)0x7fff001fef9b = t668;
    *(uint8_t*)0x7fff001fef9a = t669;
    *(uint8_t*)0x7fff001fef99 = t670;
    *(uint64_t*)0x7fff001fef98 = v12928;

    // 0x1426b0387: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t671;
    *(uint8_t*)0x7fff001fefb6 = t672;
    *(uint8_t*)0x7fff001fefb5 = t673;
    *(uint8_t*)0x7fff001fefb4 = t674;
    *(uint8_t*)0x7fff001fefb3 = t675;
    *(uint8_t*)0x7fff001fefb2 = t676;
    *(uint8_t*)0x7fff001fefb1 = t677;
    *(uint64_t*)0x7fff001fefb0 = v12997;

    // 0x1426b0411: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = 0x97;
    *(uint8_t*)0x7fff001fefde = 0x8f;
    *(uint8_t*)0x7fff001fefdd = 0x4a;
    *(uint8_t*)0x7fff001fefdc = 0x95;
    *(uint8_t*)0x7fff001fefdb = 0x6c;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0x41;
    *(uint64_t*)0x7fff001fefd8 = v13136;

    // 0x1403a90ef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1403a90f4;

    // 0x1403a90fc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1403a9100;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t678;
    *(uint8_t*)0x7fff001feff6 = t679;
    *(uint8_t*)0x7fff001feff5 = t680;
    *(uint8_t*)0x7fff001feff4 = t681;
    *(uint8_t*)0x7fff001feff3 = t682;
    *(uint8_t*)0x7fff001feff2 = t683;
    *(uint8_t*)0x7fff001feff1 = t684;
    *(uint64_t*)0x7fff001feff0 = v13289;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v13319;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x3791f2b7b5841e34: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t685;
    *(uint8_t*)0xb99c340c61646c04 = t685;

    // 0x3791f2b7b5841e36: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t686;
    *(uint8_t*)0xb99c340c61646c04 = t686;

    // 0x3791f2b7b5841e38: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t687;
    *(uint8_t*)0xb99c340c61646c04 = t687;

    // 0x3791f2b7b5841e3a: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t688;
    *(uint8_t*)0xb99c340c61646c04 = t688;

    // 0x3791f2b7b5841e3c: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t689;
    *(uint8_t*)0xb99c340c61646c04 = t689;

    // 0x3791f2b7b5841e3e: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t690;
    *(uint8_t*)0xb99c340c61646c04 = t690;

    // 0x3791f2b7b5841e40: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t691;
    *(uint8_t*)0xb99c340c61646c04 = t691;

    // 0x3791f2b7b5841e42: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t692;
    *(uint8_t*)0xb99c340c61646c04 = t692;

    // 0x3791f2b7b5841e44: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t693;
    *(uint8_t*)0xb99c340c61646c04 = t693;

    // 0x3791f2b7b5841e46: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t694;
    *(uint8_t*)0xb99c340c61646c04 = t694;

    // 0x3791f2b7b5841e48: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t695;
    *(uint8_t*)0xb99c340c61646c04 = t695;

    // 0x3791f2b7b5841e4a: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t696;
    *(uint8_t*)0xb99c340c61646c04 = t696;

    // 0x3791f2b7b5841e4c: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t697;
    *(uint8_t*)0xb99c340c61646c04 = t697;

    // 0x3791f2b7b5841e4e: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t698;
    *(uint8_t*)0xb99c340c61646c04 = t698;

    // 0x3791f2b7b5841e50: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t699;
    *(uint8_t*)0xb99c340c61646c04 = t699;

    // 0x3791f2b7b5841e52: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t700;
    *(uint8_t*)0xb99c340c61646c04 = t700;

    // 0x3791f2b7b5841e54: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t701;
    *(uint8_t*)0xb99c340c61646c04 = t701;

    // 0x3791f2b7b5841e56: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t702;
    *(uint8_t*)0xb99c340c61646c04 = t702;

    // 0x3791f2b7b5841e58: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t703;
    *(uint8_t*)0xb99c340c61646c04 = t703;

    // 0x3791f2b7b5841e5a: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t704;
    *(uint8_t*)0xb99c340c61646c04 = t704;

    // 0x3791f2b7b5841e5c: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t705;
    *(uint8_t*)0xb99c340c61646c04 = t705;

    // 0x3791f2b7b5841e5e: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t706;
    *(uint8_t*)0xb99c340c61646c04 = t706;

    // 0x3791f2b7b5841e60: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t707;
    *(uint8_t*)0xb99c340c61646c04 = t707;

    // 0x3791f2b7b5841e62: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t708;
    *(uint8_t*)0xb99c340c61646c04 = t708;

    // 0x3791f2b7b5841e64: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t709;
    *(uint8_t*)0xb99c340c61646c04 = t709;

    // 0x3791f2b7b5841e66: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t710;
    *(uint8_t*)0xb99c340c61646c04 = t710;

    // 0x3791f2b7b5841e68: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t711;
    *(uint8_t*)0xb99c340c61646c04 = t711;

    // 0x3791f2b7b5841e6a: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t712;
    *(uint8_t*)0xb99c340c61646c04 = t712;

    // 0x3791f2b7b5841e6c: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t713;
    *(uint8_t*)0xb99c340c61646c04 = t713;

    // 0x3791f2b7b5841e6e: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t714;
    *(uint8_t*)0xb99c340c61646c04 = t714;

    // 0x3791f2b7b5841e70: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t715;
    *(uint8_t*)0xb99c340c61646c04 = t715;

    // 0x3791f2b7b5841e72: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t716;
    *(uint8_t*)0xb99c340c61646c04 = t716;

    // 0x3791f2b7b5841e74: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t717;
    *(uint8_t*)0xb99c340c61646c04 = t717;

    // 0x3791f2b7b5841e76: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t718;
    *(uint8_t*)0xb99c340c61646c04 = t718;

    // 0x3791f2b7b5841e78: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t719;
    *(uint8_t*)0xb99c340c61646c04 = t719;

    // 0x3791f2b7b5841e7a: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t720;
    *(uint8_t*)0xb99c340c61646c04 = t720;

    // 0x3791f2b7b5841e7c: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t721;
    *(uint8_t*)0xb99c340c61646c04 = t721;

    // 0x3791f2b7b5841e7e: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t722;
    *(uint8_t*)0xb99c340c61646c04 = t722;

    // 0x3791f2b7b5841e80: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t723;
    *(uint8_t*)0xb99c340c61646c04 = t723;

    // 0x3791f2b7b5841e82: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t724;
    *(uint8_t*)0xb99c340c61646c04 = t724;

    // 0x3791f2b7b5841e84: add byte ptr [rax], al
    *(uint8_t*)0xb99c340c61646c04 = t725;
    *(uint8_t*)0xb99c340c61646c04 = t725;
```
