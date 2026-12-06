# Devirtualized pseudocode — chain driver_140400353

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140400353` |
| seed | `0x8c8a9498522a2948` |
| insns_emulated | `3996` |
| expected_insns | `1339` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0e535472a2392f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1259 |
| raw mem_writes | 6652 |
| stmts after lifting | 2859 |
| constant-only writes before fold | 1445 |
| constant-only writes after fold  | 1445 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 811 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x155aa171f53f6fc
   rcx = 0x1346eb1a4ce6f067
   rdx = 0xc0e535472a237ee4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc0e535472a2392f6
```

## CSE common sub-expressions

```
    t1 = (v3341 + v3333)
    t2 = (v3333 + v2055)
    t3 = (v4024 - v4026)
    t4 = (v4028 + v4064)
    t5 = (v4097 + v4026)
    t6 = (v4652 ^ v4648)
    t7 = (v4654 * v4648)
    t8 = (v4665 >> 0x3c)
    t9 = (v4674 >> 0x20)
   t10 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t11 = (v4683 ^ v4661)
   t12 = (v4709 * v4648)
   t13 = (v4724 ^ v4722)
   t14 = (v4726 * v4722)
   t15 = (v4737 >> 0x3c)
   t16 = (v4746 >> 0x20)
   t17 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t18 = (v4755 ^ v4733)
   t19 = (v4771 ^ v4769)
   t20 = (v4773 * v4769)
   t21 = (v4784 >> 0x3c)
   t22 = (v4793 >> 0x20)
   t23 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t24 = (v4762 * v4722)
   t25 = (v4802 ^ v4780)
   t26 = (v4813 * v4769)
   t27 = (v4839 ^ v4809)
   t28 = (v4859 + v4841)
   t29 = (v4820 ^ v4809)
   t30 = concat(0x0, ((v4891 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4895)
   t32 = (v4907 ^ v4905)
   t33 = (v4911 * v4905)
   t34 = (v4922 >> 0x3c)
   t35 = (v4931 >> 0x20)
   t36 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t37 = (v4940 ^ v4918)
   t38 = (v4953 * v4905)
   t39 = (v4960 ^ v4809)
   t40 = concat(extract<63:8>(v4650), ((v4979 == 1) ? 0x1 : 0x0))
   t41 = (v4909 ^ v4987)
   t42 = (v4989 * v4987)
   t43 = (v5000 >> 0x3c)
   t44 = (v5009 >> 0x20)
   t45 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t46 = (v5018 ^ v4996)
   t47 = (v5048 * v4987)
   t48 = (v5055 ^ v4809)
   t49 = concat(extract<63:8>(v4650), (((v4979 == 1) ? 0x1 : 0x0) & ((v4891 == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, ((v5088 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5092)
   t52 = zext<?>(v5372)
   t53 = zext<?>(v5375)
   t54 = (v4861 * v5376)
   t55 = (v5429 - v5394)
   t56 = (v5439 + v5394)
   t57 = (v5549 - v5541)
   t58 = (v5559 + v5551)
   t59 = (v5577 ^ v5573)
   t60 = (v5579 * v5573)
   t61 = (v5590 >> 0x3c)
   t62 = (v5599 >> 0x20)
   t63 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t64 = (v5608 ^ v5586)
   t65 = (v5623 * v5573)
   t66 = (v5636 ^ v5634)
   t67 = (v5638 * v5634)
   t68 = (v5649 >> 0x3c)
   t69 = (v5658 >> 0x20)
   t70 = (v5660 >> (zext<64>(extract<7:0>(v5651)) & 0x3f))
   t71 = (v5667 ^ v5645)
   t72 = (v5674 * v5634)
   t73 = (v5694 - v5615)
   t74 = (v5630 ^ v5681)
   t75 = concat(0x16ba88e8ac130c, ((v5747 == 1) ? 0x1 : 0x0))
   t76 = (v5757 ^ v5755)
   t77 = (v5759 * v5755)
   t78 = (v5770 >> 0x3c)
   t79 = (v5779 >> 0x20)
   t80 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
   t81 = (v5788 ^ v5766)
   t82 = (v5818 * v5755)
   t83 = (v5825 ^ v5681)
   t84 = concat(0x0, ((v5844 == 1) ? 0x1 : 0x0))
   t85 = (v5854 ^ v5852)
   t86 = (v5856 * v5852)
   t87 = (v5867 >> 0x3c)
   t88 = (v5876 >> 0x20)
   t89 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
   t90 = (v5885 ^ v5863)
   t91 = (v5892 * v5852)
   t92 = concat(0x0, (((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
   t93 = (v5899 ^ v5681)
   t94 = concat(0x16ba88e8ac130c, ((v5925 == 1) ? 0x1 : 0x0))
   t95 = (v5937 ^ v5933)
   t96 = (v5939 * v5933)
   t97 = (v5950 >> 0x3c)
   t98 = (v5959 >> 0x20)
   t99 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
  t100 = (v5968 ^ v5946)
  t101 = (v5984 ^ v5982)
  t102 = (v5986 * v5982)
  t103 = (v5997 >> 0x3c)
  t104 = (v6006 >> 0x20)
  t105 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
  t106 = (v5975 * v5933)
  t107 = (v6015 ^ v5993)
  t108 = (v6026 * v5982)
  t109 = concat(0x0, ((((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5925 == 1) ? 0x1 : 0x0)))
  t110 = (v6033 ^ v6022)
  t111 = concat(extract<63:8>(v6044), ((v6059 == 1) ? 0x1 : 0x0))
  t112 = (v6069 ^ v6067)
  t113 = (v6071 * v6067)
  t114 = (v6082 >> 0x3c)
  t115 = (v6091 >> 0x20)
  t116 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
  t117 = (v6100 ^ v6078)
  t118 = (v6124 * v6067)
  t119 = (v6131 ^ v6022)
  t120 = concat(0x613216e2cc28cf, ((v6150 == 1) ? 0x1 : 0x0))
  t121 = (v6154 ^ v6175)
  t122 = (v6177 * v6175)
  t123 = (v6188 >> 0x3c)
  t124 = (v6197 >> 0x20)
  t125 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t126 = (v6206 ^ v6184)
  t127 = (v6213 * v6175)
  t128 = (v6220 ^ v6022)
  t129 = concat(0x613216e2cc28cf, (((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v6044), ((v6246 == 1) ? 0x1 : 0x0))
  t131 = (v5575 ^ v6254)
  t132 = (v6256 * v6254)
  t133 = (v6267 >> 0x3c)
  t134 = (v6276 >> 0x20)
  t135 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t136 = (v6285 ^ v6263)
  t137 = (v6292 * v6254)
  t138 = (v6299 ^ v5681)
  t139 = (v6321 - v5615)
  t140 = (v6341 + v6333)
  t141 = concat(0x613216e2cc28cf, ((((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)) & ((v6246 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x613216e2cc28cf, (((((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)) & ((v6246 == 1) ? 0x1 : 0x0)) | ((((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5925 == 1) ? 0x1 : 0x0))))
  t143 = zext<?>(v6476)
  t144 = (v6533 - v6514)
  t145 = concat(extract<63:8>(v6263), 0x0)
  t146 = (v6815 - v5615)
  t147 = (v6849 + v6841)
  t148 = (v6859 + v3381)
  t149 = zext<?>(v6879)
  t150 = concat(extract<63:8>(v6880), 0x0)
  t151 = (v6943 & v6939)
  t152 = (v6945 + v6945)
  t153 = (v6939 + v6941)
  t154 = (v6960 - v6952)
  t155 = (v6980 & v6978)
  t156 = (v6968 & v6978)
  t157 = (v6970 & v6978)
  t158 = (v7020 - v7016)
  t159 = (v7022 + v7030)
  t160 = (v7032 * v7034)
  t161 = (v7040 >> 0x25)
  t162 = (v6941 >> 0x24)
  t163 = zext<?>(v7056)
  t164 = concat(0x0, (((~(v7073) & ~(v7077)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7081)
  t166 = zext<?>(v7144)
  t167 = zext<?>(v7153)
  t168 = zext<?>(v7162)
  t169 = (v7163 << 0x25)
  t170 = (v7171 + v6996)
  t171 = (v7186 * v7018)
  t172 = (v7030 - v7036)
  t173 = (v7188 + v7192)
  t174 = (v7200 - v7014)
  t175 = (v7208 - v7007)
  t176 = (v7178 + v7192)
  t177 = (v7224 - v7016)
  t178 = (v7216 - v7242)
  t179 = (v7022 + v7192)
  t180 = (v7192 - v7016)
  t181 = (v7296 - v7242)
  t182 = (v7312 + v7289)
  t183 = (v7036 + v7016)
  t184 = (v7260 - v7242)
  t185 = (v7328 + v7242)
  t186 = (v7414 + v7406)
  t187 = (v7458 | v7240)
  t188 = (v7485 * v3343)
  t189 = (v7496 - v7492)
  t190 = (v7492 + v3562)
  t191 = (v7601 ^ v7597)
  t192 = (v7603 * v7597)
  t193 = (v7614 >> 0x3c)
  t194 = (v7623 >> 0x20)
  t195 = (v7625 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t196 = (v7632 ^ v7610)
  t197 = (v7645 * v7597)
  t198 = (v7658 ^ v7656)
  t199 = (v7660 * v7656)
  t200 = (v7671 >> 0x3c)
  t201 = (v7680 >> 0x20)
  t202 = (v7682 >> (zext<64>(extract<7:0>(v7673)) & 0x3f))
  t203 = (v7689 ^ v7667)
  t204 = (v7696 * v7656)
  t205 = (v7703 ^ v7652)
  t206 = (v7714 ^ v7707)
  t207 = (v7716 * v7723)
  t208 = (v7729 + v7735)
  t209 = (v7771 + v7763)
  t210 = zext<?>(v7859)
  t211 = zext<?>(v7867)
  t212 = zext<?>(v7872)
  t213 = zext<?>(v7881)
  t214 = zext<?>(v7886)
  t215 = zext<?>(v7894)
  t216 = zext<?>(v7902)
  t217 = (v7910 >> 0x15)
  t218 = zext<?>(v7919)
  t219 = zext<?>(v7922)
  t220 = zext<?>(v7939)
  t221 = zext<?>(v7942)
  t222 = concat(0x0, (((~(v7959) & ~(v7963)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((~(v7976) & ~(v7980)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7991)
  t225 = zext<?>(v8002)
  t226 = zext<?>(v8011)
  t227 = (v8012 << 0x15)
  t228 = (v7903 | v8022)
  t229 = zext<?>(v8038)
  t230 = zext<?>(v8046)
  t231 = (v7857 >> 0x2a)
  t232 = zext<?>(v8061)
  t233 = zext<?>(v8064)
  t234 = zext<?>(v8086)
  t235 = zext<?>(v8089)
  t236 = concat(0x0, (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v8138)
  t238 = concat(0x0, ((v8159 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8163)
  t240 = zext<?>(v8166)
  t241 = zext<?>(v8174)
  t242 = concat(0x0, (((~(v8191) & ~(v8195)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v8199)
  t244 = zext<?>(v8202)
  t245 = zext<?>(v8211)
  t246 = concat(0x0, ((v8232 == 1) ? 0x1 : 0x0))
  t247 = (v8029 & v8236)
  t248 = zext<?>(v8245)
  t249 = zext<?>(v8248)
  t250 = zext<?>(v8256)
  t251 = zext<?>(v8264)
  t252 = zext<?>(v8277)
  t253 = zext<?>(v8285)
  t254 = zext<?>(v8294)
  t255 = zext<?>(v8303)
  t256 = (v8295 << 0x2a)
  t257 = (v8238 | v8318)
  t258 = (v8341 >> 0x3f)
  t259 = zext<?>(v8350)
  t260 = concat(extract<63:8>(v8351), extract<7:0>(v8343))
  t261 = concat(extract<63:8>(v8360), (extract<7:0>(v8360) ^ extract<7:0>(v8343)))
  t262 = concat(0x0, (((~(v8376) & ~(v8380)) == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((v8159 == 1) ? 0x1 : 0x0) & v8135))
  t264 = concat(0x0, ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8159 == 1) ? 0x1 : 0x0) & v8135)))
  t265 = zext<?>(v8398)
  t266 = concat(0x80e, ((v8412 == 1) ? 0x1 : 0x0))
  t267 = concat(0x80e, (((v8412 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8159 == 1) ? 0x1 : 0x0) & v8135))))
  t268 = concat(0x80e, ((((v8412 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8159 == 1) ? 0x1 : 0x0) & v8135))) | (((~(v8376) & ~(v8380)) == 1) ? 0x1 : 0x0)))
  t269 = concat(0x80e, (((((v8412 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8159 == 1) ? 0x1 : 0x0) & v8135))) | (((~(v8376) & ~(v8380)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8360) ^ extract<7:0>(v8343))))
  t270 = (0xee4aa + (v8445 + v8447))
  t271 = concat(0x7fff001fee, (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, (((v8232 == 1) ? 0x1 : 0x0) & v7988))
  t273 = concat(0x0, ((((~(v8191) & ~(v8195)) == 1) ? 0x1 : 0x0) | (((v8232 == 1) ? 0x1 : 0x0) & v7988)))
  t274 = zext<?>(v8530)
  t275 = zext<?>(v8539)
  t276 = concat(extract<63:8>(v8488), ((v8553 == 1) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v8488), (((v8553 == 1) ? 0x1 : 0x0) & ((((~(v8191) & ~(v8195)) == 1) ? 0x1 : 0x0) | (((v8232 == 1) ? 0x1 : 0x0) & v7988))))
  t278 = concat(extract<63:8>(v8488), ((((v8553 == 1) ? 0x1 : 0x0) & ((((~(v8191) & ~(v8195)) == 1) ? 0x1 : 0x0) | (((v8232 == 1) ? 0x1 : 0x0) & v7988))) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)))
  t279 = concat(extract<63:8>(v8488), (((((v8553 == 1) ? 0x1 : 0x0) & ((((~(v8191) & ~(v8195)) == 1) ? 0x1 : 0x0) | (((v8232 == 1) ? 0x1 : 0x0) & v7988))) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)) ^ (((((v8412 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8159 == 1) ? 0x1 : 0x0) & v8135))) | (((~(v8376) & ~(v8380)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8360) ^ extract<7:0>(v8343)))))
  t280 = zext<?>(v8579)
  t281 = (v8580 << 0x3f)
  t282 = ((extract<0:0>((v8325 >> 0x3f)) == 0) ? v8325 : (v8325 & (v8325 - 0x8000000000000000)))
  t283 = (v8590 - v8592)
  t284 = (v8594 + v8582)
  t285 = (v8651 * v7467)
  t286 = (v8691 - v8659)
  t287 = (v8699 - v8659)
  t288 = (v8659 + v4137)
  t289 = (v8798 * v8778)
  t290 = (v8852 - v8850)
  t291 = (v8880 + v8850)
  t292 = zext<?>(v8958)
  t293 = concat(extract<63:8>(v8959), (((v5088 == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0)))
  t294 = zext<?>(v8969)
  t295 = zext<?>(v8972)
  t296 = zext<?>(v8975)
  t297 = concat(extract<63:8>(v8970), ((v6059 == 1) ? 0x1 : 0x0))
  t298 = concat(extract<63:8>(v8970), (((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)))
  t299 = concat(extract<63:8>(v8970), ((((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)) & ((v6150 == 1) ? 0x1 : 0x0)))
  t300 = zext<?>(v8999)
  t301 = concat(extract<63:8>(v8970), ((v5747 == 1) ? 0x1 : 0x0))
  t302 = concat(extract<63:8>(v8970), (((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)))
  t303 = concat(extract<63:8>(v8970), ((((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)) & ((v5844 == 1) ? 0x1 : 0x0)))
  t304 = concat(extract<63:8>(v8970), (((((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)) & ((v5844 == 1) ? 0x1 : 0x0)) | ((((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)) & ((v6150 == 1) ? 0x1 : 0x0))))
  t305 = zext<?>(v9026)
  t306 = zext<?>(v9070)
  t307 = (v9101 * v8909)
  t308 = extract<127:64>((zext<?>(v9101) * 0xffffffffdfb3203f))
  t309 = (v8921 * v9094)
  t310 = (v9112 + v9104)
  t311 = (v9103 + v8905)
  t312 = (v9114 + zext<?>(v9124))
  t313 = (v9162 - v9160)
  t314 = (v9172 * v9176)
  t315 = (v9160 + v9178)
  t316 = (v9190 - v9182)
  t317 = (v9182 + v9200)
  t318 = (v9200 + v9178)
  t319 = (v9174 - v9214)
  t320 = (v9230 * v9176)
  t321 = (v9238 + v9232)
  t322 = (v9232 - v9248)
  t323 = (v9260 + v9252)
  t324 = (v8445 + v9274)
  t325 = (v9313 - v9305)
  t326 = (v9348 - v9346)
  t327 = (v9358 + v9350)
  t328 = (v9380 - v9372)
  t329 = (v9394 - v9372)
  t330 = (v9414 + v9412)
  t331 = (v9428 - v9372)
  t332 = (v9456 + v9454)
  t333 = (v9372 + v3381)
  t334 = (v9490 + v9482)
  t335 = (v9523 * v9236)
  t336 = (v9537 + v9529)
  t337 = (v9559 + v9551)
  t338 = (v9525 + v2794)
  t339 = (v9573 + v9248)
  t340 = (v9621 + v9613)
  t341 = (v9623 + v8449)
  t342 = zext<?>(v9721)
  t343 = (v9782 * v9780)
  t344 = (v9788 >> 0x20)
  t345 = (v9797 >> 0x3c)
  t346 = (v9790 >> (zext<64>(extract<7:0>(v9799)) & 0x3f))
  t347 = (v9806 ^ v9784)
  t348 = (v9813 * v9780)
  t349 = (v9820 ^ v9778)
  t350 = concat(extract<63:8>(v9717), 0x0)
  t351 = (v9835 * v9824)
  t352 = (v9841 ^ v9778)
  t353 = (v9843 ^ v9837)
  t354 = (v9857 * v9824)
  t355 = (v9863 - v9859)
  t356 = extract<63:56>(v2048)
  t357 = extract<55:48>(v2048)
  t358 = extract<47:40>(v2048)
  t359 = extract<39:32>(v2048)
  t360 = extract<31:24>(v2048)
  t361 = extract<23:16>(v2048)
  t362 = extract<15:8>(v2048)
  t363 = extract<63:56>(v2050)
  t364 = extract<55:48>(v2050)
  t365 = extract<47:40>(v2050)
  t366 = extract<39:32>(v2050)
  t367 = extract<31:24>(v2050)
  t368 = extract<23:16>(v2050)
  t369 = extract<15:8>(v2050)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2058)
  t378 = extract<55:48>(v2058)
  t379 = extract<47:40>(v2058)
  t380 = extract<39:32>(v2058)
  t381 = extract<31:24>(v2058)
  t382 = extract<23:16>(v2058)
  t383 = extract<15:8>(v2058)
  t384 = extract<63:56>(v2056)
  t385 = extract<55:48>(v2056)
  t386 = extract<47:40>(v2056)
  t387 = extract<39:32>(v2056)
  t388 = extract<31:24>(v2056)
  t389 = extract<23:16>(v2056)
  t390 = extract<15:8>(v2056)
  t391 = extract<63:56>(v2051)
  t392 = extract<55:48>(v2051)
  t393 = extract<47:40>(v2051)
  t394 = extract<39:32>(v2051)
  t395 = extract<31:24>(v2051)
  t396 = extract<23:16>(v2051)
  t397 = extract<15:8>(v2051)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2055)
  t406 = extract<55:48>(v2055)
  t407 = extract<47:40>(v2055)
  t408 = extract<39:32>(v2055)
  t409 = extract<31:24>(v2055)
  t410 = extract<23:16>(v2055)
  t411 = extract<15:8>(v2055)
  t412 = extract<63:56>(v2057)
  t413 = extract<55:48>(v2057)
  t414 = extract<47:40>(v2057)
  t415 = extract<39:32>(v2057)
  t416 = extract<31:24>(v2057)
  t417 = extract<23:16>(v2057)
  t418 = extract<15:8>(v2057)
  t419 = extract<63:56>(v2403)
  t420 = extract<55:48>(v2403)
  t421 = extract<47:40>(v2403)
  t422 = extract<39:32>(v2403)
  t423 = extract<31:24>(v2403)
  t424 = extract<23:16>(v2403)
  t425 = extract<15:8>(v2403)
  t426 = extract<63:56>(v2059)
  t427 = extract<55:48>(v2059)
  t428 = extract<47:40>(v2059)
  t429 = extract<39:32>(v2059)
  t430 = extract<31:24>(v2059)
  t431 = extract<23:16>(v2059)
  t432 = extract<15:8>(v2059)
  t433 = extract<63:56>(v2049)
  t434 = extract<55:48>(v2049)
  t435 = extract<47:40>(v2049)
  t436 = extract<39:32>(v2049)
  t437 = extract<31:24>(v2049)
  t438 = extract<23:16>(v2049)
  t439 = extract<15:8>(v2049)
  t440 = extract<63:56>(v3343)
  t441 = extract<55:48>(v3343)
  t442 = extract<47:40>(v3343)
  t443 = extract<39:32>(v3343)
  t444 = extract<31:24>(v3343)
  t445 = extract<23:16>(v3343)
  t446 = extract<15:8>(v3343)
  t447 = extract<63:56>(v3362)
  t448 = extract<55:48>(v3362)
  t449 = extract<47:40>(v3362)
  t450 = extract<39:32>(v3362)
  t451 = extract<31:24>(v3362)
  t452 = extract<23:16>(v3362)
  t453 = extract<15:8>(v3362)
  t454 = extract<63:56>(v3394)
  t455 = extract<55:48>(v3394)
  t456 = extract<47:40>(v3394)
  t457 = extract<39:32>(v3394)
  t458 = extract<31:24>(v3394)
  t459 = extract<23:16>(v3394)
  t460 = extract<15:8>(v3394)
  t461 = extract<63:56>(v3409)
  t462 = extract<55:48>(v3409)
  t463 = extract<47:40>(v3409)
  t464 = extract<39:32>(v3409)
  t465 = extract<31:24>(v3409)
  t466 = extract<23:16>(v3409)
  t467 = extract<15:8>(v3409)
  t468 = extract<63:56>(v3422)
  t469 = extract<55:48>(v3422)
  t470 = extract<47:40>(v3422)
  t471 = extract<39:32>(v3422)
  t472 = extract<31:24>(v3422)
  t473 = extract<23:16>(v3422)
  t474 = extract<15:8>(v3422)
  t475 = extract<63:56>(v3435)
  t476 = extract<55:48>(v3435)
  t477 = extract<47:40>(v3435)
  t478 = extract<39:32>(v3435)
  t479 = extract<31:24>(v3435)
  t480 = extract<23:16>(v3435)
  t481 = extract<15:8>(v3435)
  t482 = extract<63:56>(v3448)
  t483 = extract<55:48>(v3448)
  t484 = extract<47:40>(v3448)
  t485 = extract<39:32>(v3448)
  t486 = extract<31:24>(v3448)
  t487 = extract<23:16>(v3448)
  t488 = extract<15:8>(v3448)
  t489 = extract<63:56>(v3461)
  t490 = extract<55:48>(v3461)
  t491 = extract<47:40>(v3461)
  t492 = extract<39:32>(v3461)
  t493 = extract<31:24>(v3461)
  t494 = extract<23:16>(v3461)
  t495 = extract<15:8>(v3461)
  t496 = extract<63:56>(v3474)
  t497 = extract<55:48>(v3474)
  t498 = extract<47:40>(v3474)
  t499 = extract<39:32>(v3474)
  t500 = extract<31:24>(v3474)
  t501 = extract<23:16>(v3474)
  t502 = extract<15:8>(v3474)
  t503 = extract<63:56>(v3487)
  t504 = extract<55:48>(v3487)
  t505 = extract<47:40>(v3487)
  t506 = extract<39:32>(v3487)
  t507 = extract<31:24>(v3487)
  t508 = extract<23:16>(v3487)
  t509 = extract<15:8>(v3487)
  t510 = extract<63:56>(v3526)
  t511 = extract<55:48>(v3526)
  t512 = extract<47:40>(v3526)
  t513 = extract<39:32>(v3526)
  t514 = extract<31:24>(v3526)
  t515 = extract<23:16>(v3526)
  t516 = extract<15:8>(v3526)
  t517 = extract<63:56>(v4038)
  t518 = extract<55:48>(v4038)
  t519 = extract<47:40>(v4038)
  t520 = extract<39:32>(v4038)
  t521 = extract<31:24>(v4038)
  t522 = extract<23:16>(v4038)
  t523 = extract<15:8>(v4038)
  t524 = extract<63:56>(v4080)
  t525 = extract<55:48>(v4080)
  t526 = extract<47:40>(v4080)
  t527 = extract<39:32>(v4080)
  t528 = extract<31:24>(v4080)
  t529 = extract<23:16>(v4080)
  t530 = extract<15:8>(v4080)
  t531 = extract<63:56>(v4489)
  t532 = extract<55:48>(v4489)
  t533 = extract<47:40>(v4489)
  t534 = extract<39:32>(v4489)
  t535 = extract<31:24>(v4489)
  t536 = extract<23:16>(v4489)
  t537 = extract<15:8>(v4489)
  t538 = extract<63:56>(v4841)
  t539 = extract<55:48>(v4841)
  t540 = extract<47:40>(v4841)
  t541 = extract<39:32>(v4841)
  t542 = extract<31:24>(v4841)
  t543 = extract<23:16>(v4841)
  t544 = extract<15:8>(v4841)
  t545 = (v4869 - v4876)
  t546 = extract<31:0>(v4893)
  t547 = ((v4891 == 1) ? 0x1 : 0x0)
  t548 = (v4964 - v4971)
  t549 = ((v4979 == 1) ? 0x1 : 0x0)
  t550 = (v5059 - v5073)
  t551 = extract<31:0>(v5090)
  t552 = ((v5088 == 1) ? 0x1 : 0x0)
  t553 = (((v4979 == 1) ? 0x1 : 0x0) & ((v4891 == 1) ? 0x1 : 0x0))
  t554 = zext<?>(v5371)
  t555 = (v5372 & v5092)
  t556 = extract<63:56>(v5376)
  t557 = extract<55:48>(v5376)
  t558 = extract<47:40>(v5376)
  t559 = extract<39:32>(v5376)
  t560 = extract<31:24>(v5375)
  t561 = extract<23:16>(v5375)
  t562 = extract<15:8>(v5375)
  t563 = (v5732 - v5739)
  t564 = (v5829 - v5836)
  t565 = (v5910 - v5917)
  t566 = ((v5925 == 1) ? 0x1 : 0x0)
  t567 = (v6044 - v6051)
  t568 = ((v6059 == 1) ? 0x1 : 0x0)
  t569 = extract<63:56>(v6109)
  t570 = extract<55:48>(v6109)
  t571 = extract<47:40>(v6109)
  t572 = extract<39:32>(v6109)
  t573 = extract<31:24>(v6109)
  t574 = extract<23:16>(v6109)
  t575 = extract<15:8>(v6109)
  t576 = (v6135 - v6142)
  t577 = extract<63:56>(v6152)
  t578 = extract<55:48>(v6152)
  t579 = extract<47:40>(v6152)
  t580 = extract<39:32>(v6152)
  t581 = extract<31:24>(v6152)
  t582 = extract<23:16>(v6152)
  t583 = extract<15:8>(v6152)
  t584 = ((v6150 == 1) ? 0x1 : 0x0)
  t585 = (v6224 - v6238)
  t586 = ((v6246 == 1) ? 0x1 : 0x0)
  t587 = extract<63:56>(v6303)
  t588 = extract<55:48>(v6303)
  t589 = extract<47:40>(v6303)
  t590 = extract<39:32>(v6303)
  t591 = extract<31:24>(v6303)
  t592 = extract<23:16>(v6303)
  t593 = extract<15:8>(v6303)
  t594 = (((((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)) & ((v6246 == 1) ? 0x1 : 0x0)) | ((((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5925 == 1) ? 0x1 : 0x0)))
  t595 = zext<?>(v6475)
  t596 = extract<63:56>(v6514)
  t597 = extract<55:48>(v6514)
  t598 = extract<47:40>(v6514)
  t599 = extract<39:32>(v6514)
  t600 = extract<31:24>(v6514)
  t601 = extract<23:16>(v6514)
  t602 = extract<15:8>(v6514)
  t603 = extract<31:0>(v6651)
  t604 = extract<63:56>(v6920)
  t605 = extract<55:48>(v6920)
  t606 = extract<47:40>(v6920)
  t607 = extract<39:32>(v6920)
  t608 = extract<31:24>(v6920)
  t609 = extract<23:16>(v6920)
  t610 = extract<15:8>(v6920)
  t611 = (extract<31:0>(v7049) & 0x54f99e0)
  t612 = (v6996 - v6989)
  t613 = (extract<31:0>(v7079) | v7056)
  t614 = (v6989 - v6982)
  t615 = (extract<31:0>(v7042) + zext<?>(v7091))
  t616 = (v7144 - v7081)
  t617 = (v7153 + 0x6a7ccf0)
  t618 = extract<63:56>(v7439)
  t619 = extract<55:48>(v7439)
  t620 = extract<47:40>(v7439)
  t621 = extract<39:32>(v7439)
  t622 = extract<31:24>(v7439)
  t623 = extract<23:16>(v7439)
  t624 = extract<15:8>(v7439)
  t625 = extract<63:56>(v7467)
  t626 = extract<55:48>(v7467)
  t627 = extract<47:40>(v7467)
  t628 = extract<39:32>(v7467)
  t629 = extract<31:24>(v7467)
  t630 = extract<23:16>(v7467)
  t631 = extract<15:8>(v7467)
  t632 = extract<63:56>(v7531)
  t633 = extract<55:48>(v7531)
  t634 = extract<47:40>(v7531)
  t635 = extract<39:32>(v7531)
  t636 = extract<31:24>(v7531)
  t637 = extract<23:16>(v7531)
  t638 = extract<15:8>(v7531)
  t639 = (0x488b609c | extract<31:0>(v7857))
  t640 = extract<31:0>((v7853 + v7857))
  t641 = (v7867 - v7859)
  t642 = extract<31:0>(v7857)
  t643 = (v7881 & 0x1fffff)
  t644 = (v7867 & 0x1fffff)
  t645 = (v7872 & 0x1fffff)
  t646 = extract<31:0>(v7912)
  t647 = (v7919 & 0x1fffff)
  t648 = extract<31:0>((v7932 + v7912))
  t649 = (extract<31:0>(v7912) | 0xc34f1244)
  t650 = (v7886 - v7894)
  t651 = (v7902 - v7894)
  t652 = extract<31:0>(v7982)
  t653 = (v7939 + extract<31:0>(v7965))
  t654 = (v7991 - v7942)
  t655 = (v8002 - extract<31:0>(v7982))
  t656 = (v7991 & 0x1fffff)
  t657 = (v8011 & 0x1fffff)
  t658 = extract<31:0>(v8054)
  t659 = (v8061 & 0x1fffff)
  t660 = extract<31:24>(v8064)
  t661 = extract<23:16>(v8064)
  t662 = extract<15:8>(v8064)
  t663 = extract<31:0>((v8079 + v8054))
  t664 = (extract<31:0>(v8054) | 0x80e1a)
  t665 = (v7922 - v8038)
  t666 = extract<31:0>(v7965)
  t667 = (0xc34f1244 + extract<31:0>(v7965))
  t668 = (v8138 & 0x1fffff)
  t669 = extract<31:0>(v8161)
  t670 = (v8163 & extract<31:0>(v7965))
  t671 = (v8166 | extract<31:0>(v8112))
  t672 = (v8046 - v8038)
  t673 = (v7942 + v8199)
  t674 = -(v8202)
  t675 = (v8211 & 0x1fffff)
  t676 = extract<31:0>(v8234)
  t677 = (v8245 & v8199)
  t678 = (v8248 | extract<31:0>(v8197))
  t679 = (v8086 + v8174)
  t680 = (v8264 & 0x1fffff)
  t681 = (v8264 - v8089)
  t682 = (v8285 - v8256)
  t683 = (0x1fffff & v8294)
  t684 = extract<31:24>(v8303)
  t685 = extract<23:16>(v8303)
  t686 = extract<15:8>(v8303)
  t687 = extract<31:0>(v8343)
  t688 = (v8064 - v8277)
  t689 = (v8174 + 0x80e1a)
  t690 = (v8398 & 0x1fffff)
  t691 = (v8303 - v8277)
  t692 = extract<63:56>(v8449)
  t693 = extract<55:48>(v8449)
  t694 = extract<47:40>(v8449)
  t695 = extract<39:32>(v8449)
  t696 = extract<31:24>(v8449)
  t697 = extract<23:16>(v8449)
  t698 = extract<15:8>(v8449)
  t699 = extract<63:56>(v8475)
  t700 = extract<55:48>(v8475)
  t701 = extract<47:40>(v8475)
  t702 = extract<39:32>(v8475)
  t703 = extract<31:24>(v8475)
  t704 = extract<23:16>(v8475)
  t705 = extract<15:8>(v8475)
  t706 = extract<63:56>(v8488)
  t707 = extract<55:48>(v8488)
  t708 = extract<47:40>(v8488)
  t709 = extract<39:32>(v8488)
  t710 = extract<31:24>(v8488)
  t711 = extract<23:16>(v8488)
  t712 = extract<15:8>(v8488)
  t713 = (v8256 + v8089)
  t714 = -(v8530)
  t715 = (v8539 & 0x1fffff)
  t716 = (((((v8553 == 1) ? 0x1 : 0x0) & ((((~(v8191) & ~(v8195)) == 1) ? 0x1 : 0x0) | (((v8232 == 1) ? 0x1 : 0x0) & v7988))) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)) ^ (((((v8412 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8159 == 1) ? 0x1 : 0x0) & v8135))) | (((~(v8376) & ~(v8380)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8360) ^ extract<7:0>(v8343))))
  t717 = zext<?>(v8578)
  t718 = extract<63:56>(v8616)
  t719 = extract<55:48>(v8616)
  t720 = extract<47:40>(v8616)
  t721 = extract<39:32>(v8616)
  t722 = extract<31:24>(v8616)
  t723 = extract<23:16>(v8616)
  t724 = extract<15:8>(v8616)
  t725 = extract<63:56>(v8757)
  t726 = extract<55:48>(v8757)
  t727 = extract<47:40>(v8757)
  t728 = extract<39:32>(v8757)
  t729 = extract<31:24>(v8757)
  t730 = extract<23:16>(v8757)
  t731 = extract<15:8>(v8757)
  t732 = extract<63:56>(v8822)
  t733 = extract<55:48>(v8822)
  t734 = extract<47:40>(v8822)
  t735 = extract<39:32>(v8822)
  t736 = extract<31:24>(v8822)
  t737 = extract<23:16>(v8822)
  t738 = extract<15:8>(v8822)
  t739 = extract<63:56>(v8884)
  t740 = extract<55:48>(v8884)
  t741 = extract<47:40>(v8884)
  t742 = extract<39:32>(v8884)
  t743 = extract<31:24>(v8884)
  t744 = extract<23:16>(v8884)
  t745 = extract<15:8>(v8884)
  t746 = (((v5088 == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0))
  t747 = zext<?>(v8968)
  t748 = (v8972 & v8969)
  t749 = extract<31:0>(v8992)
  t750 = (((((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)) & ((v5844 == 1) ? 0x1 : 0x0)) | ((((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)) & ((v6150 == 1) ? 0x1 : 0x0)))
  t751 = zext<?>(v9025)
  t752 = (0x1 | v8975)
  t753 = extract<63:56>(v9130)
  t754 = extract<55:48>(v9130)
  t755 = extract<47:40>(v9130)
  t756 = extract<39:32>(v9130)
  t757 = extract<31:24>(v9130)
  t758 = extract<23:16>(v9130)
  t759 = extract<15:8>(v9130)
  t760 = extract<63:56>(v9122)
  t761 = extract<55:48>(v9122)
  t762 = extract<47:40>(v9122)
  t763 = extract<39:32>(v9122)
  t764 = extract<31:24>(v9122)
  t765 = extract<23:16>(v9122)
  t766 = extract<15:8>(v9122)
  t767 = extract<63:56>(v9327)
  t768 = extract<55:48>(v9327)
  t769 = extract<47:40>(v9327)
  t770 = extract<39:32>(v9327)
  t771 = extract<31:24>(v9327)
  t772 = extract<23:16>(v9327)
  t773 = extract<15:8>(v9327)
  t774 = extract<63:56>(v9504)
  t775 = extract<55:48>(v9504)
  t776 = extract<47:40>(v9504)
  t777 = extract<39:32>(v9504)
  t778 = extract<31:24>(v9504)
  t779 = extract<23:16>(v9504)
  t780 = extract<15:8>(v9504)
  t781 = concat(v9139, v9140, v9141, v9142, v9143, v9144, v9145, v9146, v9150, v9151, v9152, v9153, v9154, v9155, v9156, v9157)
  t782 = extract<63:56>(v9687)
  t783 = extract<55:48>(v9687)
  t784 = extract<47:40>(v9687)
  t785 = extract<39:32>(v9687)
  t786 = extract<31:24>(v9687)
  t787 = extract<23:16>(v9687)
  t788 = extract<15:8>(v9687)
  t789 = extract<63:56>(v9717)
  t790 = extract<55:48>(v9717)
  t791 = extract<47:40>(v9717)
  t792 = extract<39:32>(v9717)
  t793 = extract<31:24>(v9717)
  t794 = extract<23:16>(v9717)
  t795 = extract<15:8>(v9717)
  t796 = extract<7:0>(v9859)
  t797 = (0x2 * extract<7:0>(v9859))
  t798 = (0x3 * extract<7:0>(v9859))
  t799 = (0x4 * extract<7:0>(v9859))
  t800 = (0x5 * extract<7:0>(v9859))
  t801 = (0x6 * extract<7:0>(v9859))
  t802 = (0x7 * extract<7:0>(v9859))
  t803 = (0x8 * extract<7:0>(v9859))
  t804 = (0x9 * extract<7:0>(v9859))
  t805 = (0xa * extract<7:0>(v9859))
  t806 = (0xb * extract<7:0>(v9859))
  t807 = (0xc * extract<7:0>(v9859))
  t808 = (0xd * extract<7:0>(v9859))
  t809 = (0xe * extract<7:0>(v9859))
  t810 = (0xf * extract<7:0>(v9859))
  t811 = (0x10 * extract<7:0>(v9859))
  t812 = (0x11 * extract<7:0>(v9859))
  t813 = (0x12 * extract<7:0>(v9859))
  t814 = (0x13 * extract<7:0>(v9859))
  t815 = (0x14 * extract<7:0>(v9859))
  t816 = (0x15 * extract<7:0>(v9859))
  t817 = (0x16 * extract<7:0>(v9859))
  t818 = (0x17 * extract<7:0>(v9859))
  t819 = (0x18 * extract<7:0>(v9859))
  t820 = (0x19 * extract<7:0>(v9859))
  t821 = (0x1a * extract<7:0>(v9859))
  t822 = (0x1b * extract<7:0>(v9859))
  t823 = (0x1c * extract<7:0>(v9859))
  t824 = (0x1d * extract<7:0>(v9859))
  t825 = (0x1e * extract<7:0>(v9859))
  t826 = (0x1f * extract<7:0>(v9859))
  t827 = (0x20 * extract<7:0>(v9859))
  t828 = (0x21 * extract<7:0>(v9859))
  t829 = (0x22 * extract<7:0>(v9859))
  t830 = (0x23 * extract<7:0>(v9859))
  t831 = (0x24 * extract<7:0>(v9859))
  t832 = (0x25 * extract<7:0>(v9859))
  t833 = (0x26 * extract<7:0>(v9859))
  t834 = (0x27 * extract<7:0>(v9859))
  t835 = (0x28 * extract<7:0>(v9859))
  t836 = (0x29 * extract<7:0>(v9859))
  t837 = (0x2a * extract<7:0>(v9859))
  t838 = (0x2b * extract<7:0>(v9859))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141710437: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405910fc: mov rbp, rsp
    rbp = v2770;

    // 0x140591106: mov r13, r12
    r13 = v2673;

    // 0x140591109: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140591118: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140591120: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140591147: mov rdi, rcx
    rdi = v2837;

    // 0x14059115c: mov rax, rcx
    rax = v2854;

    // 0x14059116f: imul rcx, rdi
    rcx = v2885;

    // 0x140591183: mov rdi, rsi
    rdi = v2807;

    // 0x14059119e: mov rax, rdi
    rax = v2935;

    // 0x1405911a4: mov r8, rax
    r8 = v2946;

    // 0x1405911bb: mov rax, rcx
    rax = v2928;

    // 0x1405911c1: add rax, r8
    rax = v2951;

    // 0x1405911e0: mov rdi, rax
    rdi = v2974;

    // 0x140591206: mov r8, rax
    r8 = v2974;

    // 0x1405912a9: btr rcx, 0x3f
    rcx = v3177;

    // 0x1405912d2: mov r12, qword ptr [r13 + 0xa8]
    r12 = v2315;

    // 0x1405912d9: mov rax, rdx
    rax = v3310;

    // 0x1405912df: mov rdi, qword ptr [r13 + 0x30]
    rdi = v2050;

    // 0x1405912e3: add rdi, rax
    rdi = t1;

    // 0x1405912ed: add rax, qword ptr [r13 + 0x100]
    rax = t2;

    // 0x1405912fb: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140591306: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140591315: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x14059131d: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140591328: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x140591336: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x140591344: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x140591352: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x140591360: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x140591387: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x1405913c1: mov rdi, r9
    rdi = v3581;

    // 0x1405913ca: mov r10, qword ptr [rbp - 0x38]
    r10 = v2837;

    // 0x1405913ce: imul rdx, r10
    rdx = v3593;

    // 0x1405913e3: mov rsi, rdi
    rsi = v3585;

    // 0x1405913f6: imul r8, r10
    r8 = v3647;

    // 0x140591429: mov r11, qword ptr [rbp - 0x48]
    r11 = v2854;

    // 0x14059142d: mov rdx, r11
    rdx = v3710;

    // 0x140591440: imul rsi, r10
    rsi = v3724;

    // 0x140591444: mov r15, qword ptr [rbp - 0x108]
    r15 = v2794;

    // 0x140591462: mov rsi, r9
    rsi = v3581;

    // 0x140591468: mov rdx, rsi
    rdx = v3776;

    // 0x14059147b: imul r8, r10
    r8 = v3796;

    // 0x140591496: mov rcx, r11
    rcx = v3710;

    // 0x1405914a9: imul r8, r10
    r8 = v3856;

    // 0x1405914c4: mov r8, rsi
    r8 = v3776;

    // 0x1405914d7: imul r11, r10
    r11 = v3916;

    // 0x140591509: imul r11, r10
    r11 = v3985;

    // 0x14059151a: mov rax, r9
    rax = v3581;

    // 0x14059151d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3409;

    // 0x140591521: sub rax, r11
    rax = t3;

    // 0x140591524: mov rdx, r10
    rdx = v3601;

    // 0x140591527: imul rdx, rax
    rdx = v4028;

    // 0x140591549: add rax, rsi
    rax = t4;

    // 0x14059154c: imul rax, r10
    rax = v4072;

    // 0x14059157f: mov r10, r12
    r10 = v3329;

    // 0x1405915bf: mov r13, r10
    r13 = v4127;

    // 0x1405915c9: mov r8, r9
    r8 = v3581;

    // 0x1405915df: mov r9, r15
    r9 = v3736;

    // 0x1405915e2: mov r12, r15
    r12 = v3736;

    // 0x140591661: mov r15, qword ptr [rbp - 0x38]
    r15 = v2837;

    // 0x140591665: imul r12, r15
    r12 = v4324;

    // 0x14059167b: mov rax, rcx
    rax = v4411;

    // 0x14059169f: sub rcx, rsi
    rcx = v4451;

    // 0x1405916af: lea rax, [rdx + r11]
    rax = t5;

    // 0x1405916bd: add rdx, rsi
    rdx = v4510;

    // 0x1405916d1: mov r11, rbx
    r11 = v2809;

    // 0x1405916f4: imul r14, r15
    r14 = v4567;

    // 0x14059172b: mov rdx, rax
    rdx = v4632;

    // 0x14059172e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4187;

    // 0x140591743: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3422;

    // 0x140591747: mov r12, rbx
    r12 = v4650;

    // 0x14059174a: xor r12, r14
    r12 = t6;

    // 0x14059174d: imul r12, r14
    r12 = t7;

    // 0x140591751: mov rcx, r12
    rcx = v4661;

    // 0x140591754: shr rcx, 0x3c
    rcx = t8;

    // 0x140591758: mov rax, r12
    rax = v4661;

    // 0x14059175b: shr rax, 0x20
    rax = t9;

    // 0x14059175f: shr rax, cl
    rax = t10;

    // 0x140591762: add rdx, rsi
    rdx = v4640;

    // 0x14059176c: xor rax, r12
    rax = t11;

    // 0x14059176f: imul rax, r14
    rax = t12;

    // 0x140591773: mov rdx, rax
    rdx = v4716;

    // 0x140591780: mov r12, rbx
    r12 = v4650;

    // 0x140591783: xor r12, r14
    r12 = t13;

    // 0x140591786: imul r12, r14
    r12 = t14;

    // 0x14059178a: mov rcx, r12
    rcx = v4733;

    // 0x14059178d: shr rcx, 0x3c
    rcx = t15;

    // 0x140591791: mov rsi, r12
    rsi = v4733;

    // 0x140591794: shr rsi, 0x20
    rsi = t16;

    // 0x140591798: shr rsi, cl
    rsi = t17;

    // 0x14059179b: xor rsi, r12
    rsi = t18;

    // 0x1405917a8: mov rax, rbx
    rax = v4650;

    // 0x1405917ab: xor rax, r12
    rax = t19;

    // 0x1405917ae: imul rax, r12
    rax = t20;

    // 0x1405917b2: mov rcx, rax
    rcx = v4780;

    // 0x1405917b5: shr rcx, 0x3c
    rcx = t21;

    // 0x1405917b9: mov r13, rax
    r13 = v4780;

    // 0x1405917bc: shr r13, 0x20
    r13 = t22;

    // 0x1405917c0: shr r13, cl
    r13 = t23;

    // 0x1405917c3: imul rsi, r14
    rsi = t24;

    // 0x1405917c7: xor r13, rax
    r13 = t25;

    // 0x1405917ca: imul r13, r12
    r13 = t26;

    // 0x1405917d9: mov rdi, rdx
    rdi = v4720;

    // 0x1405917dc: xor rdi, rsi
    rdi = t27;

    // 0x1405917f0: add r14, rdi
    r14 = t28;

    // 0x1405917f3: xor r13, rsi
    r13 = t29;

    // 0x140591805: sete cl
    rcx = t30;

    // 0x140591808: mov edi, ecx
    rdi = t31;

    // 0x14059181a: mov r12, rbx
    r12 = v4650;

    // 0x14059181d: mov r10, rbx
    r10 = v4650;

    // 0x140591820: xor r12, rax
    r12 = t32;

    // 0x140591823: imul r12, rax
    r12 = t33;

    // 0x140591827: mov rcx, r12
    rcx = v4918;

    // 0x14059182a: shr rcx, 0x3c
    rcx = t34;

    // 0x14059182e: mov r13, r12
    r13 = v4918;

    // 0x140591831: shr r13, 0x20
    r13 = t35;

    // 0x140591835: shr r13, cl
    r13 = t36;

    // 0x140591842: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3746;

    // 0x14059184a: xor r13, r12
    r13 = t37;

    // 0x14059184d: imul r13, rax
    r13 = t38;

    // 0x140591851: xor r13, rsi
    r13 = t39;

    // 0x140591861: sete bl
    rbx = t40;

    // 0x140591871: xor r10, rax
    r10 = t41;

    // 0x140591874: imul r10, rax
    r10 = t42;

    // 0x140591878: mov rcx, r10
    rcx = v4996;

    // 0x14059187b: shr rcx, 0x3c
    rcx = t43;

    // 0x14059187f: mov r12, r10
    r12 = v4996;

    // 0x140591882: shr r12, 0x20
    r12 = t44;

    // 0x140591886: shr r12, cl
    r12 = t45;

    // 0x140591893: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3816;

    // 0x14059189b: xor r12, r10
    r12 = t46;

    // 0x14059189e: imul r12, rax
    r12 = t47;

    // 0x1405918a2: xor r12, rsi
    r12 = t48;

    // 0x1405918a5: and bl, dil
    rbx = t49;

    // 0x1405918b7: sete cl
    rcx = t50;

    // 0x1405918ba: mov edi, ecx
    rdi = t51;

    // 0x1405918cc: mov r8, qword ptr [rbp - 0x28]
    r8 = v3407;

    // 0x1405918d0: mov r10, r8
    r10 = v5104;

    // 0x1405918da: mov rcx, r10
    rcx = v5115;

    // 0x1405918e1: mov rsi, r10
    rsi = v5115;

    // 0x1405918f5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3876;

    // 0x14059190f: mov rdx, r8
    rdx = v5104;

    // 0x140591919: mov rcx, rdx
    rcx = v5172;

    // 0x140591920: mov r10, rdx
    r10 = v5172;

    // 0x14059194b: mov r12, r8
    r12 = v5104;

    // 0x140591955: mov rcx, r12
    rcx = v5239;

    // 0x14059195c: mov r10, r12
    r10 = v5239;

    // 0x14059197a: mov r12, r8
    r12 = v5104;

    // 0x14059197d: mov r9, r8
    r9 = v5104;

    // 0x140591987: mov rcx, r12
    rcx = v5299;

    // 0x14059198e: mov r13, r12
    r13 = v5299;

    // 0x1405919bf: movzx edx, bl
    rdx = t52;

    // 0x1405919c2: and edx, edi
    rdx = t53;

    // 0x1405919c8: imul r14, rdx
    r14 = t54;

    // 0x1405919e7: sub rdx, r14
    rdx = t55;

    // 0x1405919ea: imul rdx, rdi
    rdx = v5431;

    // 0x1405919fc: mov r8, rax
    r8 = v5454;

    // 0x140591a17: mov rcx, r9
    rcx = v5483;

    // 0x140591a1e: mov rdi, r9
    rdi = v5483;

    // 0x140591a39: add rdx, r14
    rdx = t56;

    // 0x140591a3c: mov rax, rdi
    rax = v5523;

    // 0x140591a3f: sub rax, rdx
    rax = t57;

    // 0x140591a4c: add r9, rax
    r9 = t58;

    // 0x140591a5d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3474;

    // 0x140591a64: mov r10, r13
    r10 = v5575;

    // 0x140591a67: xor r10, rax
    r10 = t59;

    // 0x140591a6a: imul r10, rax
    r10 = t60;

    // 0x140591a6e: mov rcx, r10
    rcx = v5586;

    // 0x140591a71: shr rcx, 0x3c
    rcx = t61;

    // 0x140591a75: mov rsi, r10
    rsi = v5586;

    // 0x140591a78: shr rsi, 0x20
    rsi = t62;

    // 0x140591a7c: shr rsi, cl
    rsi = t63;

    // 0x140591a7f: add r9, rdx
    r9 = v5541;

    // 0x140591a82: xor rsi, r10
    rsi = t64;

    // 0x140591a85: imul rsi, rax
    rsi = t65;

    // 0x140591a93: mov rdx, r13
    rdx = v5575;

    // 0x140591a96: xor rdx, rax
    rdx = t66;

    // 0x140591a99: imul rdx, rax
    rdx = t67;

    // 0x140591a9d: mov rcx, rdx
    rcx = v5645;

    // 0x140591aa0: shr rcx, 0x3c
    rcx = t68;

    // 0x140591aa4: mov rbx, rdx
    rbx = v5645;

    // 0x140591aa7: shr rbx, 0x20
    rbx = t69;

    // 0x140591aab: shr rbx, cl
    rbx = t70;

    // 0x140591aae: xor rbx, rdx
    rbx = t71;

    // 0x140591ab1: imul rbx, rax
    rbx = t72;

    // 0x140591ab5: mov rax, qword ptr [rbp - 0x48]
    rax = v4411;

    // 0x140591ac6: sub rcx, r9
    rcx = t73;

    // 0x140591adb: xor rsi, rbx
    rsi = t74;

    // 0x140591aeb: sete dil
    rdi = t75;

    // 0x140591afd: mov rsi, r13
    rsi = v5575;

    // 0x140591b00: xor rsi, rax
    rsi = t76;

    // 0x140591b03: imul rsi, rax
    rsi = t77;

    // 0x140591b07: mov rcx, rsi
    rcx = v5766;

    // 0x140591b0a: shr rcx, 0x3c
    rcx = t78;

    // 0x140591b0e: mov r10, rsi
    r10 = v5766;

    // 0x140591b11: shr r10, 0x20
    r10 = t79;

    // 0x140591b15: shr r10, cl
    r10 = t80;

    // 0x140591b22: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3947;

    // 0x140591b2e: xor r10, rsi
    r10 = t81;

    // 0x140591b31: imul r10, rax
    r10 = t82;

    // 0x140591b35: xor r10, rbx
    r10 = t83;

    // 0x140591b45: sete r15b
    r15 = t84;

    // 0x140591b5a: mov rsi, r13
    rsi = v5575;

    // 0x140591b5d: xor rsi, rax
    rsi = t85;

    // 0x140591b60: imul rsi, rax
    rsi = t86;

    // 0x140591b64: mov rcx, rsi
    rcx = v5863;

    // 0x140591b67: shr rcx, 0x3c
    rcx = t87;

    // 0x140591b6b: mov r10, rsi
    r10 = v5863;

    // 0x140591b6e: shr r10, 0x20
    r10 = t88;

    // 0x140591b72: shr r10, cl
    r10 = t89;

    // 0x140591b75: xor r10, rsi
    r10 = t90;

    // 0x140591b78: imul r10, rax
    r10 = t91;

    // 0x140591b7c: and r15b, dil
    r15 = t92;

    // 0x140591b7f: xor r10, rbx
    r10 = t93;

    // 0x140591b8f: sete dil
    rdi = t94;

    // 0x140591ba1: mov r8, qword ptr [rbp - 0x18]
    r8 = v3409;

    // 0x140591ba5: mov rax, r8
    rax = v5935;

    // 0x140591ba8: xor rax, r10
    rax = t95;

    // 0x140591bab: imul rax, r10
    rax = t96;

    // 0x140591baf: mov rcx, rax
    rcx = v5946;

    // 0x140591bb2: shr rcx, 0x3c
    rcx = t97;

    // 0x140591bb6: mov rsi, rax
    rsi = v5946;

    // 0x140591bb9: shr rsi, 0x20
    rsi = t98;

    // 0x140591bbd: shr rsi, cl
    rsi = t99;

    // 0x140591bc0: xor rsi, rax
    rsi = t100;

    // 0x140591bcd: mov r14, r8
    r14 = v5935;

    // 0x140591bd0: xor r14, rax
    r14 = t101;

    // 0x140591bd3: imul r14, rax
    r14 = t102;

    // 0x140591bd7: mov rcx, r14
    rcx = v5993;

    // 0x140591bda: shr rcx, 0x3c
    rcx = t103;

    // 0x140591bde: mov r12, r14
    r12 = v5993;

    // 0x140591be1: shr r12, 0x20
    r12 = t104;

    // 0x140591be5: shr r12, cl
    r12 = t105;

    // 0x140591be8: imul rsi, r10
    rsi = t106;

    // 0x140591bec: xor r12, r14
    r12 = t107;

    // 0x140591bef: imul r12, rax
    r12 = t108;

    // 0x140591bf3: and r15b, dil
    r15 = t109;

    // 0x140591bf6: xor r12, rsi
    r12 = t110;

    // 0x140591c06: sete r12b
    r12 = t111;

    // 0x140591c18: mov r10, r8
    r10 = v5935;

    // 0x140591c1b: xor r10, rax
    r10 = t112;

    // 0x140591c1e: imul r10, rax
    r10 = t113;

    // 0x140591c22: mov rcx, r10
    rcx = v6078;

    // 0x140591c25: shr rcx, 0x3c
    rcx = t114;

    // 0x140591c29: mov r14, r10
    r14 = v6078;

    // 0x140591c2c: shr r14, 0x20
    r14 = t115;

    // 0x140591c30: shr r14, cl
    r14 = t116;

    // 0x140591c3d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3487;

    // 0x140591c41: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4005;

    // 0x140591c4c: xor r14, r10
    r14 = t117;

    // 0x140591c4f: imul r14, rax
    r14 = t118;

    // 0x140591c53: xor r14, rsi
    r14 = t119;

    // 0x140591c63: mov rax, qword ptr [rbp - 0x110]
    rax = v3461;

    // 0x140591c6a: mov rdi, r8
    rdi = v5935;

    // 0x140591c6d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4038;

    // 0x140591c75: sete r11b
    r11 = t120;

    // 0x140591c87: xor rdi, rax
    rdi = t121;

    // 0x140591c8a: imul rdi, rax
    rdi = t122;

    // 0x140591c8e: mov rcx, rdi
    rcx = v6184;

    // 0x140591c91: shr rcx, 0x3c
    rcx = t123;

    // 0x140591c95: mov r8, rdi
    r8 = v6184;

    // 0x140591c98: shr r8, 0x20
    r8 = t124;

    // 0x140591c9c: shr r8, cl
    r8 = t125;

    // 0x140591c9f: xor r8, rdi
    r8 = t126;

    // 0x140591ca2: imul r8, rax
    r8 = t127;

    // 0x140591ca6: xor r8, rsi
    r8 = t128;

    // 0x140591ca9: and r11b, r12b
    r11 = t129;

    // 0x140591cb9: sete r12b
    r12 = t130;

    // 0x140591ccb: xor r13, rax
    r13 = t131;

    // 0x140591cce: imul r13, rax
    r13 = t132;

    // 0x140591cd2: mov rcx, r13
    rcx = v6263;

    // 0x140591cd5: shr rcx, 0x3c
    rcx = t133;

    // 0x140591cd9: mov rdi, r13
    rdi = v6263;

    // 0x140591cdc: shr rdi, 0x20
    rdi = t134;

    // 0x140591ce0: shr rdi, cl
    rdi = t135;

    // 0x140591ce3: xor rdi, r13
    rdi = t136;

    // 0x140591ce6: imul rdi, rax
    rdi = t137;

    // 0x140591cea: xor rdi, rbx
    rdi = t138;

    // 0x140591cf4: mov rax, rdi
    rax = v6303;

    // 0x140591cf7: sub rax, r9
    rax = t139;

    // 0x140591cfa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5717;

    // 0x140591cfe: sub rax, rdx
    rax = v6323;

    // 0x140591d0b: add r8, rax
    r8 = t140;

    // 0x140591d2b: mov rax, rdi
    rax = v6355;

    // 0x140591d35: mov rcx, rax
    rcx = v6370;

    // 0x140591d3c: mov rsi, rax
    rsi = v6370;

    // 0x140591d53: mov rbx, rdi
    rbx = v6355;

    // 0x140591d5d: mov rcx, rbx
    rcx = v6417;

    // 0x140591d64: mov r14, rbx
    r14 = v6417;

    // 0x140591d79: and r11b, r12b
    r11 = t141;

    // 0x140591d7c: or r11b, r15b
    r11 = t142;

    // 0x140591d7f: movzx eax, r11b
    rax = t143;

    // 0x140591d8e: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4187;

    // 0x140591da2: add rcx, r9
    rcx = v5615;

    // 0x140591db3: sub rbx, rcx
    rbx = t144;

    // 0x140591de3: mov r10, rdi
    r10 = v6355;

    // 0x140591ded: mov rcx, r10
    rcx = v6594;

    // 0x140591df4: mov r11, r10
    r11 = v6594;

    // 0x140591e15: sete r13b
    r13 = t145;

    // 0x140591e27: mov r10, rdi
    r10 = v6355;

    // 0x140591e31: mov rcx, r10
    rcx = v6668;

    // 0x140591e38: mov r11, r10
    r11 = v6668;

    // 0x140591e70: mov rcx, rdi
    rcx = v6740;

    // 0x140591e77: mov r10, rdi
    r10 = v6740;

    // 0x140591e81: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4137;

    // 0x140591e88: mov r11, qword ptr [rbp - 0x78]
    r11 = v4080;

    // 0x140591e8c: mov r12, qword ptr [rbp - 0x70]
    r12 = v4489;

    // 0x140591ea2: mov rax, r10
    rax = v6797;

    // 0x140591ea5: sub rax, r9
    rax = t146;

    // 0x140591ea8: sub rax, qword ptr [rbp - 0x20]
    rax = v6817;

    // 0x140591eac: sub rax, r8
    rax = v6825;

    // 0x140591eaf: sub rax, rbx
    rax = v6833;

    // 0x140591ebc: add rcx, rax
    rcx = t147;

    // 0x140591ebf: mov rax, qword ptr [rbp - 0x18]
    rax = v6514;

    // 0x140591ec3: add rax, qword ptr [rbp - 0x118]
    rax = t148;

    // 0x140591eca: add rax, rbx
    rax = v6861;

    // 0x140591ecd: mov rsi, rax
    rsi = v6869;

    // 0x140591ed0: mov eax, r13d
    rax = t149;

    // 0x140591ed3: and al, r14b
    rax = t150;

    // 0x140591ed6: and al, dl
    rax = t150;

    // 0x140591ee6: add rsi, rcx
    rsi = v6877;

    // 0x140591ef7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3422;

    // 0x140591efb: mov rax, rsi
    rax = v6941;

    // 0x140591efe: and rax, rcx
    rax = t151;

    // 0x140591f01: add rax, rax
    rax = t152;

    // 0x140591f04: add rcx, rsi
    rcx = t153;

    // 0x140591f07: mov r11, rcx
    r11 = v6960;

    // 0x140591f0a: sub rcx, rax
    rcx = t154;

    // 0x140591f17: mov rbx, rsi
    rbx = v6941;

    // 0x140591f1a: and rbx, rax
    rbx = t155;

    // 0x140591f1d: and r11, rax
    r11 = t156;

    // 0x140591f20: and rcx, rax
    rcx = t157;

    // 0x140591f2d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4539;

    // 0x140591f37: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4127;

    // 0x140591f42: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3394;

    // 0x140591f49: mov rdi, r13
    rdi = v7018;

    // 0x140591f4c: sub rdi, r15
    rdi = t158;

    // 0x140591f59: lea r8, [rdi + rdx]
    r8 = t159;

    // 0x140591f5d: mov rax, qword ptr [rbp - 0x40]
    rax = v5376;

    // 0x140591f61: imul r8, rax
    r8 = t160;

    // 0x140591f65: mov r9, rsi
    r9 = v6941;

    // 0x140591f68: shr r9, 0x25
    r9 = t161;

    // 0x140591f6c: shr rsi, 0x24
    rsi = t162;

    // 0x140591f70: and esi, 0x54f99e0
    rsi = t163;

    // 0x140591f7b: seta al
    rax = t164;

    // 0x140591f7e: or eax, esi
    rax = t165;

    // 0x140591f8a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4343;

    // 0x140591f8e: mov rsi, qword ptr [rsi + r11]
    rsi = v6769;

    // 0x140591f96: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4358;

    // 0x140591f9a: mov rbx, qword ptr [rsi + r11]
    rbx = v6769;

    // 0x140591fa2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4373;

    // 0x140591fa9: mov rsi, qword ptr [rsi + r11]
    rsi = v6769;

    // 0x140591fb4: adc r9d, 0
    r9 = t166;

    // 0x140591fb8: sub r9d, eax
    r9 = t167;

    // 0x140591fbb: add r9d, 0x6a7ccf0
    r9 = t168;

    // 0x140591fc2: shl r9, 0x25
    r9 = t169;

    // 0x140591fc6: add r9, rcx
    r9 = t170;

    // 0x140591fd3: imul rax, r13
    rax = t171;

    // 0x140591fd7: sub rdx, r8
    rdx = t172;

    // 0x140591fda: add rax, rdx
    rax = t173;

    // 0x140591fdd: sub rax, r14
    rax = t174;

    // 0x140591fe0: sub rax, r10
    rax = t175;

    // 0x140591fe3: add r9, rdx
    r9 = t176;

    // 0x140591fe6: sub r9, r15
    r9 = t177;

    // 0x140591fe9: mov r14, qword ptr [rbp - 0x60]
    r14 = v5411;

    // 0x140591fed: imul r9, r14
    r9 = v7232;

    // 0x140591ff1: sub rax, r9
    rax = t178;

    // 0x140591ff4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5454;

    // 0x140591fff: add rdi, rdx
    rdi = t179;

    // 0x140592002: mov r11, r12
    r11 = v7005;

    // 0x14059200e: mov r10, rbx
    r10 = v7116;

    // 0x140592014: sub rdx, r15
    rdx = t180;

    // 0x140592017: sub rdx, r9
    rdx = t181;

    // 0x14059201a: sub rdx, rax
    rdx = v7304;

    // 0x14059201d: add rdx, r10
    rdx = t182;

    // 0x140592020: add r8, r15
    r8 = t183;

    // 0x140592023: sub rdi, r9
    rdi = t184;

    // 0x140592026: add r8, r9
    r8 = t185;

    // 0x140592029: sub rdi, rax
    rdi = v7336;

    // 0x14059202c: add r8, rax
    r8 = v7344;

    // 0x14059202f: mov r15, qword ptr [rbp - 0x58]
    r15 = v6479;

    // 0x140592033: mov rax, r15
    rax = v7368;

    // 0x140592036: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5704;

    // 0x14059203d: or rax, rbx
    rax = v7372;

    // 0x140592044: mov rcx, rax
    rcx = v7374;

    // 0x14059204e: sub rdx, rdi
    rdx = v7320;

    // 0x140592051: add r8, rdi
    r8 = v7360;

    // 0x14059205e: add r9, r8
    r9 = t186;

    // 0x140592061: mov rax, qword ptr [rbp - 0x20]
    rax = v6898;

    // 0x140592065: or rax, qword ptr [rbp - 0x38]
    rax = v6543;

    // 0x14059206d: mov rdi, rax
    rdi = v7426;

    // 0x140592070: add r9, rdx
    r9 = v7416;

    // 0x14059207a: mov rax, qword ptr [rbp - 0x40]
    rax = v5376;

    // 0x14059207e: or rax, r14
    rax = t187;

    // 0x140592081: or rax, rsi
    rax = v7460;

    // 0x140592088: or rcx, rax
    rcx = v7467;

    // 0x14059208b: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t188;

    // 0x140592093: mov rax, qword ptr [rbp - 0xb8]
    rax = v3362;

    // 0x14059209a: sub rax, rcx
    rax = t189;

    // 0x14059209d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t190;

    // 0x1405920a8: mov r12, rdi
    r12 = v7437;

    // 0x1405920af: add rcx, rax
    rcx = v7506;

    // 0x1405920c0: mov r10, qword ptr [rbp - 0x28]
    r10 = v3407;

    // 0x1405920c4: mov rcx, r10
    rcx = v7567;

    // 0x1405920f0: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3474;

    // 0x1405920f7: mov r9, r11
    r9 = v7599;

    // 0x1405920fa: xor r9, r8
    r9 = t191;

    // 0x1405920fd: imul r9, r8
    r9 = t192;

    // 0x140592101: mov rcx, r9
    rcx = v7610;

    // 0x140592104: shr rcx, 0x3c
    rcx = t193;

    // 0x140592108: mov rdi, r9
    rdi = v7610;

    // 0x14059210b: shr rdi, 0x20
    rdi = t194;

    // 0x14059210f: shr rdi, cl
    rdi = t195;

    // 0x140592120: xor rdi, r9
    rdi = t196;

    // 0x140592123: imul rdi, r8
    rdi = t197;

    // 0x140592131: mov r8, r11
    r8 = v7599;

    // 0x140592134: xor r8, rsi
    r8 = t198;

    // 0x140592137: imul r8, rsi
    r8 = t199;

    // 0x14059213b: mov rcx, r8
    rcx = v7667;

    // 0x14059213e: shr rcx, 0x3c
    rcx = t200;

    // 0x140592142: mov r9, r8
    r9 = v7667;

    // 0x140592145: shr r9, 0x20
    r9 = t201;

    // 0x140592149: shr r9, cl
    r9 = t202;

    // 0x14059214c: xor r9, r8
    r9 = t203;

    // 0x14059214f: imul r9, rsi
    r9 = t204;

    // 0x140592153: xor r9, rdi
    r9 = t205;

    // 0x140592160: xor rcx, r9
    rcx = t206;

    // 0x140592171: imul rcx, rsi
    rcx = t207;

    // 0x140592175: mov rsi, r13
    rsi = v7641;

    // 0x14059217e: add rcx, rsi
    rcx = t208;

    // 0x140592185: sub rcx, rdx
    rcx = v7751;

    // 0x140592192: add rsi, rcx
    rsi = t209;

    // 0x140592195: mov rcx, r10
    rcx = v7567;

    // 0x140592198: add rax, r10
    rax = v7567;

    // 0x1405921a9: add rax, rdx
    rax = v7783;

    // 0x1405921ac: sub r13, rdx
    r13 = v7641;

    // 0x1405921af: add r13, rcx
    r13 = v7793;

    // 0x1405921b6: add rax, rsi
    rax = v7797;

    // 0x1405921b9: sub r13, rsi
    r13 = v7813;

    // 0x1405921c0: add r13, rax
    r13 = v7825;

    // 0x1405921c3: mov r15, qword ptr [rbp - 0x50]
    r15 = v7116;

    // 0x1405921ca: mov r14, qword ptr [rbp - 0x68]
    r14 = v3487;

    // 0x1405921ce: or eax, r14d
    rax = t210;

    // 0x1405921d1: lea r9d, [r15 + r14]
    r9 = t211;

    // 0x1405921d5: mov ebx, r9d
    rbx = t211;

    // 0x1405921d8: sub r9d, eax
    r9 = t212;

    // 0x1405921db: mov eax, r14d
    rax = t213;

    // 0x1405921e4: and eax, r8d
    rax = t214;

    // 0x1405921e7: and ebx, r8d
    rbx = t215;

    // 0x1405921ea: and r9d, r8d
    r9 = t216;

    // 0x1405921ed: mov rcx, r14
    rcx = v7857;

    // 0x1405921f0: shr rcx, 0x15
    rcx = t217;

    // 0x1405921f4: mov edi, ecx
    rdi = t218;

    // 0x1405921f6: and edi, r8d
    rdi = t219;

    // 0x1405921f9: mov rsi, r15
    rsi = v7853;

    // 0x140592200: lea r8d, [rsi + rcx]
    r8 = t220;

    // 0x140592204: or ecx, esi
    rcx = t221;

    // 0x14059220a: seta dl
    rdx = t222;

    // 0x140592212: seta al
    rax = t223;

    // 0x140592218: add r8d, edx
    r8 = t224;

    // 0x14059221b: mov ebx, r8d
    rbx = t224;

    // 0x14059221e: sub r8d, ecx
    r8 = t225;

    // 0x140592221: sub r8d, eax
    r8 = t226;

    // 0x140592224: mov r10d, r8d
    r10 = t226;

    // 0x140592227: shl r8, 0x15
    r8 = t227;

    // 0x14059222b: or r9, r8
    r9 = t228;

    // 0x140592233: and ebx, eax
    rbx = t229;

    // 0x140592235: and r10d, eax
    r10 = t230;

    // 0x140592238: shr r14, 0x2a
    r14 = t231;

    // 0x14059223c: mov r8d, r14d
    r8 = t232;

    // 0x14059223f: and r8d, eax
    r8 = t233;

    // 0x14059224d: lea eax, [r15 + r14]
    rax = t234;

    // 0x140592251: or r14d, r15d
    r14 = t235;

    // 0x140592259: seta r11b
    r11 = t236;

    // 0x14059225d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4518;

    // 0x140592264: mov r8, qword ptr [rbp - 0x130]
    r8 = v4690;

    // 0x14059226b: mov r12, qword ptr [rbp - 0x128]
    r12 = v4824;

    // 0x14059227c: add esi, edx
    rsi = t237;

    // 0x140592286: sete dil
    rdi = t238;

    // 0x14059228a: mov esi, edi
    rsi = t239;

    // 0x14059228c: and esi, edx
    rsi = t240;

    // 0x14059228e: or esi, r11d
    rsi = t241;

    // 0x140592297: seta r12b
    r12 = t242;

    // 0x14059229b: mov edx, dword ptr [rbp - 0x28]
    rdx = t243;

    // 0x14059229e: add ecx, edx
    rcx = t244;

    // 0x1405922a0: neg ecx
    rcx = t245;

    // 0x1405922ab: sete r8b
    r8 = t246;

    // 0x1405922b9: and r9, rcx
    r9 = t247;

    // 0x1405922bc: mov ebx, r8d
    rbx = t248;

    // 0x1405922bf: and ebx, edx
    rbx = t249;

    // 0x1405922c1: or ebx, r12d
    rbx = t250;

    // 0x1405922c4: add eax, esi
    rax = t251;

    // 0x1405922c6: mov r10d, eax
    r10 = t251;

    // 0x1405922ce: and r10d, ecx
    r10 = t252;

    // 0x1405922d1: sub eax, r14d
    rax = t253;

    // 0x1405922d4: sub eax, ebx
    rax = t254;

    // 0x1405922d6: and ecx, eax
    rcx = t255;

    // 0x1405922de: shl rax, 0x2a
    rax = t256;

    // 0x1405922e2: or r9, rax
    r9 = t257;

    // 0x1405922e5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7116;

    // 0x1405922ed: mov rax, qword ptr [rbp - 0x68]
    rax = v3487;

    // 0x1405922f1: shr rax, 0x3f
    rax = t258;

    // 0x1405922f5: mov edx, eax
    rdx = t259;

    // 0x1405922f7: xor dl, cl
    rdx = t260;

    // 0x1405922f9: or al, cl
    rax = v8343;

    // 0x1405922fb: xor al, dl
    rax = t261;

    // 0x140592304: seta cl
    rcx = t262;

    // 0x140592307: and dil, byte ptr [rbp - 0xb0]
    rdi = t263;

    // 0x14059230e: or r11b, dil
    r11 = t264;

    // 0x140592311: add esi, r15d
    rsi = t265;

    // 0x14059231a: sete r15b
    r15 = t266;

    // 0x14059231e: and r15b, r11b
    r15 = t267;

    // 0x140592321: or r15b, cl
    r15 = t268;

    // 0x140592324: xor r15b, al
    r15 = t269;

    // 0x140592338: mov rax, qword ptr [rbp - 0x18]
    rax = v6920;

    // 0x14059233c: lea rcx, [rdi + rax + 0xee4aa]
    rcx = t270;

    // 0x140592348: mov rax, qword ptr [rbp - 0x150]
    rax = v2792;

    // 0x140592352: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7439;

    // 0x14059235d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7531;

    // 0x14059236c: mov r13, rax
    r13 = v8462;

    // 0x14059236f: seta al
    rax = t271;

    // 0x140592372: and r8b, byte ptr [rbp - 0x28]
    r8 = t272;

    // 0x140592376: or r12b, r8b
    r12 = t273;

    // 0x140592379: add ebx, r14d
    rbx = t274;

    // 0x14059237c: neg ebx
    rbx = t275;

    // 0x140592384: sete cl
    rcx = t276;

    // 0x140592387: and cl, r12b
    rcx = t277;

    // 0x14059238a: or cl, al
    rcx = t278;

    // 0x14059238c: xor cl, r15b
    rcx = t279;

    // 0x14059238f: movzx eax, cl
    rax = t280;

    // 0x140592392: shl rax, 0x3f
    rax = t281;

    // 0x140592396: btr r9, 0x3f
    r9 = t282;

    // 0x14059239b: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3435;

    // 0x1405923a2: sub r9, rcx
    r9 = t283;

    // 0x1405923a5: add r9, rax
    r9 = t284;

    // 0x1405923a8: mov r11, qword ptr [rbp - 0x30]
    r11 = v7437;

    // 0x1405923b0: add r9, rcx
    r9 = v8592;

    // 0x1405923cb: mov r9, qword ptr [rbp - 0x180]
    r9 = v2807;

    // 0x1405923d2: lea rax, [rdx + r9]
    rax = v8637;

    // 0x1405923d6: mov r10, qword ptr [rbp - 0x140]
    r10 = v4107;

    // 0x1405923e0: imul rax, qword ptr [rbp - 0x80]
    rax = t285;

    // 0x140592401: add rcx, rdx
    rcx = v8637;

    // 0x140592404: add r8, rdx
    r8 = v8637;

    // 0x14059240d: sub rcx, rax
    rcx = t286;

    // 0x140592410: sub r8, rax
    r8 = t287;

    // 0x140592413: add rax, qword ptr [rbp - 0x100]
    rax = t288;

    // 0x14059241a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7374;

    // 0x140592425: sub r8, rcx
    r8 = v8715;

    // 0x140592428: add rax, rcx
    rax = v8723;

    // 0x14059242f: add rax, r8
    rax = v8745;

    // 0x140592439: mov rax, rsi
    rax = v8731;

    // 0x14059243c: mov r8, qword ptr [rbp - 0x110]
    r8 = v3461;

    // 0x140592455: add rcx, r8
    rcx = v8778;

    // 0x140592462: imul rdx, r8
    rdx = t289;

    // 0x140592474: add r8, rdx
    r8 = v8800;

    // 0x14059247b: add r8, rcx
    r8 = v8790;

    // 0x14059248b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7101;

    // 0x14059248f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3474;

    // 0x140592496: sub rdx, rcx
    rdx = t290;

    // 0x14059249f: mov r14, qword ptr [rbp - 0x20]
    r14 = v6898;

    // 0x1405924a3: or rax, r14
    rax = v8864;

    // 0x1405924a6: imul rax, rdx
    rax = v8854;

    // 0x1405924aa: add rax, rcx
    rax = t291;

    // 0x1405924be: mov r11, qword ptr [rbp - 0x160]
    r11 = v3513;

    // 0x1405924cd: mov r10, qword ptr [rbp - 0x168]
    r10 = v3500;

    // 0x1405924d7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4539;

    // 0x1405924e1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4187;

    // 0x1405924ea: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4411;

    // 0x1405924f4: mov eax, dword ptr [rbp - 0xdc]
    rax = t292;

    // 0x1405924fa: and al, byte ptr [rbp - 9]
    rax = t293;

    // 0x1405924fd: movzx eax, al
    rax = t294;

    // 0x140592500: mov r15d, dword ptr [rbp - 0xe0]
    r15 = t295;

    // 0x140592507: and r15d, eax
    r15 = t296;

    // 0x14059250a: mov al, byte ptr [rbp - 5]
    rax = t297;

    // 0x14059250d: and al, byte ptr [rbp - 4]
    rax = t298;

    // 0x140592510: and al, byte ptr [rbp - 6]
    rax = t299;

    // 0x140592513: mov r12d, eax
    r12 = t300;

    // 0x140592516: mov al, byte ptr [rbp - 8]
    rax = t301;

    // 0x140592519: and al, byte ptr [rbp - 7]
    rax = t302;

    // 0x14059251c: and al, byte ptr [rbp - 0x90]
    rax = t303;

    // 0x140592522: or al, r12b
    rax = t304;

    // 0x140592525: movzx eax, al
    rax = t305;

    // 0x140592538: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5411;

    // 0x14059253f: or r9d, r15d
    r9 = t306;

    // 0x140592542: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5454;

    // 0x140592549: or r9d, r15d
    r9 = t306;

    // 0x14059254c: or r9d, eax
    r9 = t306;

    // 0x14059254f: or r9d, edx
    r9 = t306;

    // 0x140592552: mov rax, r9
    rax = v9094;

    // 0x140592555: mul r11
    rax = t307;
    rdx = t308;

    // 0x140592558: imul r10, r9
    r10 = t309;

    // 0x14059255c: mov r9, r10
    r9 = v9108;

    // 0x14059255f: add r9, rdx
    r9 = t310;

    // 0x140592562: add rax, rcx
    rax = t311;

    // 0x140592565: adc r9, r8
    r9 = t312;

    // 0x140592576: mov r9, qword ptr [rbp - 0x178]
    r9 = v3448;

    // 0x14059257d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3526;

    // 0x140592584: sub rcx, r9
    rcx = t313;

    // 0x140592587: mov rax, rcx
    rax = v9164;

    // 0x14059258a: mov r10, rcx
    r10 = v9164;

    // 0x14059258d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5376;

    // 0x140592591: imul rax, rdx
    rax = t314;

    // 0x140592595: add r9, rax
    r9 = t315;

    // 0x140592598: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3487;

    // 0x14059259c: sub rcx, r9
    rcx = t316;

    // 0x14059259f: imul rcx, rbx
    rcx = v9192;

    // 0x1405925a3: mov r8, rbx
    r8 = v9061;

    // 0x1405925a6: add r9, rcx
    r9 = t317;

    // 0x1405925a9: add rcx, rax
    rcx = t318;

    // 0x1405925ac: sub r10, rcx
    r10 = t319;

    // 0x1405925b9: imul rcx, rdx
    rcx = t320;

    // 0x1405925bd: mov rbx, rdx
    rbx = v9176;

    // 0x1405925ca: add rax, rcx
    rax = t321;

    // 0x1405925cd: imul rax, r8
    rax = v9240;

    // 0x1405925d1: sub rcx, rax
    rcx = t322;

    // 0x1405925de: add rdx, rcx
    rdx = t323;

    // 0x1405925e5: sub rcx, rdx
    rcx = v9252;

    // 0x1405925e8: add rdi, rcx
    rdi = t324;

    // 0x1405925ef: or rsi, r15
    rsi = v9078;

    // 0x1405925f6: add r10, r9
    r10 = v9206;

    // 0x1405925f9: mov r8, qword ptr [rbp - 0x88]
    r8 = v7131;

    // 0x140592600: sub r8, r10
    r8 = t325;

    // 0x140592608: add r8, r10
    r8 = v9305;

    // 0x140592612: mov r9, qword ptr [rbp - 0x148]
    r9 = v4841;

    // 0x140592619: mov r10, qword ptr [rbp - 0x138]
    r10 = v5523;

    // 0x140592620: sub r10, r9
    r10 = t326;

    // 0x14059262d: add r8, r10
    r8 = t327;

    // 0x140592634: add r8, r9
    r8 = v9346;

    // 0x140592641: sub r9, r8
    r9 = t328;

    // 0x14059264c: mov r10, qword ptr [rbp - 0x98]
    r10 = v6303;

    // 0x140592653: sub r10, r8
    r10 = t329;

    // 0x140592656: sub r10, r9
    r10 = v9396;

    // 0x140592659: mov r11, r10
    r11 = v9404;

    // 0x140592666: add r10, r11
    r10 = t330;

    // 0x14059266e: mov r11, qword ptr [rbp - 0x78]
    r11 = v6797;

    // 0x140592672: sub r11, r8
    r11 = t331;

    // 0x140592675: sub r11, r9
    r11 = v9430;

    // 0x140592678: sub r11, r10
    r11 = v9438;

    // 0x14059267b: mov r15, r11
    r15 = v9446;

    // 0x140592688: add r11, r15
    r11 = t332;

    // 0x14059268b: add r8, qword ptr [rbp - 0x118]
    r8 = t333;

    // 0x140592692: add r8, r9
    r8 = v9466;

    // 0x140592695: add r8, r10
    r8 = v9474;

    // 0x1405926a2: add r9, r8
    r9 = t334;

    // 0x1405926a9: add r9, r11
    r9 = v9492;

    // 0x1405926bd: imul r8, rbx
    r8 = t335;

    // 0x1405926c1: sub rcx, rdi
    rcx = v9274;

    // 0x1405926ce: add r9, rcx
    r9 = t336;

    // 0x1405926d6: sub rcx, r9
    rcx = v9529;

    // 0x1405926e3: add r10, rcx
    r10 = t337;

    // 0x1405926ea: add r8, qword ptr [rbp - 0x108]
    r8 = t338;

    // 0x1405926f1: add r8, rax
    r8 = t339;

    // 0x1405926f4: add r8, rdx
    r8 = v9581;

    // 0x1405926f7: add r8, rdi
    r8 = v9589;

    // 0x1405926fa: add r8, r9
    r8 = v9597;

    // 0x1405926fd: add r8, r10
    r8 = v9605;

    // 0x14059270a: add rax, r8
    rax = t340;

    // 0x14059270d: add rax, qword ptr [rbp - 0x18]
    rax = t341;

    // 0x140592711: mov r12, r13
    r12 = v8512;

    // 0x14059271b: pop rbp
    rbp = v2057;

    // 0x1404906a7: mov rsp, r12
    rsp = v9639;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8475;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8488;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7845;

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
    r9 = v8616;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8757;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8822;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8884;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t342;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9327;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9667;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9667;

    // 0x140016112: imul r9, r8
    r9 = t343;

    // 0x140016116: mov r10, r9
    r10 = v9784;

    // 0x140016119: shr r10, 0x20
    r10 = t344;

    // 0x14001611d: mov rcx, r9
    rcx = v9784;

    // 0x140016120: shr rcx, 0x3c
    rcx = t345;

    // 0x140016124: shr r10, cl
    r10 = t346;

    // 0x140016127: xor r10, r9
    r10 = t347;

    // 0x14001612a: imul r10, r8
    r10 = t348;

    // 0x14001612e: xor r10, rax
    r10 = t349;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t350;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t351;

    // 0x140016155: xor rcx, rax
    rcx = t352;

    // 0x140016158: xor rcx, rdx
    rcx = t353;

    // 0x140016165: imul rax, r10
    rax = t354;

    // 0x140016170: sub rdx, rax
    rdx = t355;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t356;
    *(uint8_t*)0x7fff001fee4e = t357;
    *(uint8_t*)0x7fff001fee4d = t358;
    *(uint8_t*)0x7fff001fee4c = t359;
    *(uint8_t*)0x7fff001fee4b = t360;
    *(uint8_t*)0x7fff001fee4a = t361;
    *(uint8_t*)0x7fff001fee49 = t362;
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
    *(uint8_t*)0x7fff001fee77 = t363;
    *(uint8_t*)0x7fff001fee76 = t364;
    *(uint8_t*)0x7fff001fee75 = t365;
    *(uint8_t*)0x7fff001fee74 = t366;
    *(uint8_t*)0x7fff001fee73 = t367;
    *(uint8_t*)0x7fff001fee72 = t368;
    *(uint8_t*)0x7fff001fee71 = t369;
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
    *(uint8_t*)0x7fff001fee97 = t370;
    *(uint8_t*)0x7fff001fee96 = t371;
    *(uint8_t*)0x7fff001fee95 = t372;
    *(uint8_t*)0x7fff001fee94 = t373;
    *(uint8_t*)0x7fff001fee93 = t374;
    *(uint8_t*)0x7fff001fee92 = t375;
    *(uint8_t*)0x7fff001fee91 = t376;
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
    *(uint8_t*)0x7fff001feecf = t377;
    *(uint8_t*)0x7fff001feece = t378;
    *(uint8_t*)0x7fff001feecd = t379;
    *(uint8_t*)0x7fff001feecc = t380;
    *(uint8_t*)0x7fff001feecb = t381;
    *(uint8_t*)0x7fff001feeca = t382;
    *(uint8_t*)0x7fff001feec9 = t383;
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
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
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
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t398;
    *(uint8_t*)0x7fff001fef3e = t399;
    *(uint8_t*)0x7fff001fef3d = t400;
    *(uint8_t*)0x7fff001fef3c = t401;
    *(uint8_t*)0x7fff001fef3b = t402;
    *(uint8_t*)0x7fff001fef3a = t403;
    *(uint8_t*)0x7fff001fef39 = t404;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t405;
    *(uint8_t*)0x7fff001fef46 = t406;
    *(uint8_t*)0x7fff001fef45 = t407;
    *(uint8_t*)0x7fff001fef44 = t408;
    *(uint8_t*)0x7fff001fef43 = t409;
    *(uint8_t*)0x7fff001fef42 = t410;
    *(uint8_t*)0x7fff001fef41 = t411;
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
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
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
    *(uint8_t*)0x7fff001fef97 = t419;
    *(uint8_t*)0x7fff001fef96 = t420;
    *(uint8_t*)0x7fff001fef95 = t421;
    *(uint8_t*)0x7fff001fef94 = t422;
    *(uint8_t*)0x7fff001fef93 = t423;
    *(uint8_t*)0x7fff001fef92 = t424;
    *(uint8_t*)0x7fff001fef91 = t425;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t426;
    *(uint8_t*)0x7fff001fef9e = t427;
    *(uint8_t*)0x7fff001fef9d = t428;
    *(uint8_t*)0x7fff001fef9c = t429;
    *(uint8_t*)0x7fff001fef9b = t430;
    *(uint8_t*)0x7fff001fef9a = t431;
    *(uint8_t*)0x7fff001fef99 = t432;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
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

    // 0x14040036a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141710448: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141710459: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405910fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t412;
    *(uint8_t*)0x7fff001fee36 = t413;
    *(uint8_t*)0x7fff001fee35 = t414;
    *(uint8_t*)0x7fff001fee34 = t415;
    *(uint8_t*)0x7fff001fee33 = t416;
    *(uint8_t*)0x7fff001fee32 = t417;
    *(uint8_t*)0x7fff001fee31 = t418;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140591111: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x140591141: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x725484faaf36d46;

    // 0x14059114a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2837;

    // 0x140591158: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2854;

    // 0x140591186: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2807;

    // 0x1405911e9: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059121d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059122f: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140591277: mov byte ptr [rbp - 0xb], dl
    *(uint8_t*)0x7fff001fee25 = 0xe;

    // 0x14059127c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140591289: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405912cb: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1405912e6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t440;
    *(uint8_t*)0x7fff001fed76 = t441;
    *(uint8_t*)0x7fff001fed75 = t442;
    *(uint8_t*)0x7fff001fed74 = t443;
    *(uint8_t*)0x7fff001fed73 = t444;
    *(uint8_t*)0x7fff001fed72 = t445;
    *(uint8_t*)0x7fff001fed71 = t446;
    *(uint64_t*)0x7fff001fed70 = v3343;

    // 0x1405912f4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t447;
    *(uint8_t*)0x7fff001fed7e = t448;
    *(uint8_t*)0x7fff001fed7d = t449;
    *(uint8_t*)0x7fff001fed7c = t450;
    *(uint8_t*)0x7fff001fed7b = t451;
    *(uint8_t*)0x7fff001fed7a = t452;
    *(uint8_t*)0x7fff001fed79 = t453;
    *(uint64_t*)0x7fff001fed78 = v3362;

    // 0x1405912ff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xa1;
    *(uint8_t*)0x7fff001fed1e = 0x46;
    *(uint8_t*)0x7fff001fed1d = 0xa9;
    *(uint8_t*)0x7fff001fed1c = 0xc6;
    *(uint8_t*)0x7fff001fed1b = 0x8b;
    *(uint8_t*)0x7fff001fed1a = 0xe6;
    *(uint8_t*)0x7fff001fed19 = 0x23;
    *(uint64_t*)0x7fff001fed18 = v3381;

    // 0x14059130a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t454;
    *(uint8_t*)0x7fff001fed96 = t455;
    *(uint8_t*)0x7fff001fed95 = t456;
    *(uint8_t*)0x7fff001fed94 = t457;
    *(uint8_t*)0x7fff001fed93 = t458;
    *(uint8_t*)0x7fff001fed92 = t459;
    *(uint8_t*)0x7fff001fed91 = t460;
    *(uint64_t*)0x7fff001fed90 = v3394;

    // 0x140591319: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v3409;

    // 0x140591324: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t468;
    *(uint8_t*)0x7fff001fee06 = t469;
    *(uint8_t*)0x7fff001fee05 = t470;
    *(uint8_t*)0x7fff001fee04 = t471;
    *(uint8_t*)0x7fff001fee03 = t472;
    *(uint8_t*)0x7fff001fee02 = t473;
    *(uint8_t*)0x7fff001fee01 = t474;
    *(uint64_t*)0x7fff001fee00 = v3422;

    // 0x14059132f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v3435;

    // 0x14059133d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t482;
    *(uint8_t*)0x7fff001fecbe = t483;
    *(uint8_t*)0x7fff001fecbd = t484;
    *(uint8_t*)0x7fff001fecbc = t485;
    *(uint8_t*)0x7fff001fecbb = t486;
    *(uint8_t*)0x7fff001fecba = t487;
    *(uint8_t*)0x7fff001fecb9 = t488;
    *(uint64_t*)0x7fff001fecb8 = v3448;

    // 0x14059134b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t489;
    *(uint8_t*)0x7fff001fed26 = t490;
    *(uint8_t*)0x7fff001fed25 = t491;
    *(uint8_t*)0x7fff001fed24 = t492;
    *(uint8_t*)0x7fff001fed23 = t493;
    *(uint8_t*)0x7fff001fed22 = t494;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v3461;

    // 0x140591359: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t496;
    *(uint8_t*)0x7fff001fed66 = t497;
    *(uint8_t*)0x7fff001fed65 = t498;
    *(uint8_t*)0x7fff001fed64 = t499;
    *(uint8_t*)0x7fff001fed63 = t500;
    *(uint8_t*)0x7fff001fed62 = t501;
    *(uint8_t*)0x7fff001fed61 = t502;
    *(uint64_t*)0x7fff001fed60 = v3474;

    // 0x140591367: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t503;
    *(uint8_t*)0x7fff001fedce = t504;
    *(uint8_t*)0x7fff001fedcd = t505;
    *(uint8_t*)0x7fff001fedcc = t506;
    *(uint8_t*)0x7fff001fedcb = t507;
    *(uint8_t*)0x7fff001fedca = t508;
    *(uint8_t*)0x7fff001fedc9 = t509;
    *(uint64_t*)0x7fff001fedc8 = v3487;

    // 0x140591372: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3500;

    // 0x140591380: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3513;

    // 0x14059138e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t510;
    *(uint8_t*)0x7fff001fecc6 = t511;
    *(uint8_t*)0x7fff001fecc5 = t512;
    *(uint8_t*)0x7fff001fecc4 = t513;
    *(uint8_t*)0x7fff001fecc3 = t514;
    *(uint8_t*)0x7fff001fecc2 = t515;
    *(uint8_t*)0x7fff001fecc1 = t516;
    *(uint64_t*)0x7fff001fecc0 = v3526;

    // 0x14059139f: mov qword ptr [r8 + r11], rcx
    *(uint64_t*)0x7fff001feca0 = v3292;

    // 0x1405913b3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x20;
    *(uint8_t*)0x7fff001fed86 = 0x48;
    *(uint8_t*)0x7fff001fed85 = 0x92;
    *(uint8_t*)0x7fff001fed84 = 0xae;
    *(uint64_t*)0x7fff001fed80 = v3562;

    // 0x140591418: mov dword ptr [r8 + rdx], esi
    *(uint32_t*)0x7fff001feca0 = 0x204cdfc1;

    // 0x140591451: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3746;

    // 0x140591485: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3816;

    // 0x1405914b3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3876;

    // 0x1405914db: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3407;

    // 0x1405914e5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x75;
    *(uint8_t*)0x7fff001feda6 = 0x13;
    *(uint8_t*)0x7fff001feda5 = 0x57;
    *(uint8_t*)0x7fff001feda4 = 0xd5;
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0x50;
    *(uint64_t*)0x7fff001feda0 = v3947;

    // 0x140591513: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4005;

    // 0x14059152b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v4038;

    // 0x140591550: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t524;
    *(uint8_t*)0x7fff001fedbe = t525;
    *(uint8_t*)0x7fff001fedbd = t526;
    *(uint8_t*)0x7fff001fedbc = t527;
    *(uint8_t*)0x7fff001fedbb = t528;
    *(uint8_t*)0x7fff001fedba = t529;
    *(uint8_t*)0x7fff001fedb9 = t530;
    *(uint64_t*)0x7fff001fedb8 = v4080;

    // 0x14059156e: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xe0;
    *(uint8_t*)0x7fff001fecf6 = 0x85;
    *(uint8_t*)0x7fff001fecf5 = 0xe1;
    *(uint8_t*)0x7fff001fecf4 = 0x69;
    *(uint8_t*)0x7fff001fecf3 = 0x5a;
    *(uint8_t*)0x7fff001fecf2 = 0x3b;
    *(uint8_t*)0x7fff001fecf1 = 0xaf;
    *(uint64_t*)0x7fff001fecf0 = v4107;

    // 0x140591588: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x20;
    *(uint8_t*)0x7fff001fed36 = 0x38;
    *(uint8_t*)0x7fff001fed35 = 0x69;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0x48;
    *(uint8_t*)0x7fff001fed32 = 0x8b;
    *(uint8_t*)0x7fff001fed31 = 0x60;
    *(uint64_t*)0x7fff001fed30 = v4137;

    // 0x140591599: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x9b3bfbb6a9d35275;

    // 0x14059159c: setb byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1405915ac: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x9b3bfbb6a9d35276;

    // 0x1405915c2: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v4127;

    // 0x14059163f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4187;

    // 0x14059164a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4343;

    // 0x140591652: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4358;

    // 0x14059165a: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4373;

    // 0x140591675: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xf374a518df1ed992;

    // 0x14059167e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4411;

    // 0x1405916b3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v4489;

    // 0x1405916c0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint64_t*)0x7fff001fed88 = v4518;

    // 0x140591765: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x1;
    *(uint8_t*)0x7fff001fed01 = 0x60;
    *(uint64_t*)0x7fff001fed00 = v4690;

    // 0x1405917d2: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4824;

    // 0x1405917df: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t538;
    *(uint8_t*)0x7fff001fecee = t539;
    *(uint8_t*)0x7fff001feced = t540;
    *(uint8_t*)0x7fff001fecec = t541;
    *(uint8_t*)0x7fff001feceb = t542;
    *(uint8_t*)0x7fff001fecea = t543;
    *(uint8_t*)0x7fff001fece9 = t544;
    *(uint64_t*)0x7fff001fece8 = v4841;

    // 0x140591802: cmp r13, rax
    *(bytes<0>*)<sym> = t545;

    // 0x140591808: mov edi, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x14059180a: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t547;
    *(uint32_t*)0x7fff001fed50 = t546;

    // 0x14059185e: cmp r13, rax
    *(bytes<0>*)<sym> = t548;

    // 0x140591864: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee27 = t549;

    // 0x1405918b4: cmp r12, rax
    *(bytes<0>*)<sym> = t550;

    // 0x1405918ba: mov edi, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x1405918bc: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t552;
    *(uint32_t*)0x7fff001fed54 = t551;

    // 0x1405919bf: movzx edx, bl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x1405919c2: and edx, edi
    *(bytes<0>*)<sym> = t555;

    // 0x1405919c4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t556;
    *(uint8_t*)0x7fff001fedf6 = t557;
    *(uint8_t*)0x7fff001fedf5 = t558;
    *(uint8_t*)0x7fff001fedf4 = t559;
    *(uint8_t*)0x7fff001fedf3 = t560;
    *(uint8_t*)0x7fff001fedf2 = t561;
    *(uint8_t*)0x7fff001fedf1 = t562;
    *(uint64_t*)0x7fff001fedf0 = v5376;

    // 0x1405919cc: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x61;
    *(uint8_t*)0x7fff001fed6e = 0x32;
    *(uint8_t*)0x7fff001fed6d = 0x16;
    *(uint8_t*)0x7fff001fed6c = 0xe2;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0xcf;
    *(uint64_t*)0x7fff001fed68 = v4539;

    // 0x1405919d9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5411;

    // 0x1405919ff: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5454;

    // 0x140591a32: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x16;
    *(uint8_t*)0x7fff001fecfe = 0xba;
    *(uint8_t*)0x7fff001fecfd = 0x88;
    *(uint8_t*)0x7fff001fecfc = 0xe8;
    *(uint8_t*)0x7fff001fecfb = 0xac;
    *(uint8_t*)0x7fff001fecfa = 0x13;
    *(uint8_t*)0x7fff001fecf9 = 0xc;
    *(uint64_t*)0x7fff001fecf8 = v5523;

    // 0x140591acc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5704;

    // 0x140591ad7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5717;

    // 0x140591ae8: cmp rsi, rax
    *(bytes<0>*)<sym> = t563;

    // 0x140591b29: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x204cdfc1;

    // 0x140591b42: cmp r10, rax
    *(bytes<0>*)<sym> = t564;

    // 0x140591b8c: cmp r10, rax
    *(bytes<0>*)<sym> = t565;

    // 0x140591b93: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = t566;
    *(uint8_t*)0x7fff001fee29 = t566;

    // 0x140591c03: cmp r12, rax
    *(bytes<0>*)<sym> = t567;

    // 0x140591c0a: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t568;
    *(uint8_t*)0x7fff001fee2b = t568;

    // 0x140591c48: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001feca7 = t569;
    *(uint8_t*)0x7fff001feca6 = t570;
    *(uint8_t*)0x7fff001feca5 = t571;
    *(uint8_t*)0x7fff001feca4 = t572;
    *(uint8_t*)0x7fff001feca3 = t573;
    *(uint8_t*)0x7fff001feca2 = t574;
    *(uint8_t*)0x7fff001feca1 = t575;
    *(uint64_t*)0x7fff001feca0 = v6109;

    // 0x140591c60: cmp r14, rax
    *(bytes<0>*)<sym> = t576;

    // 0x140591c71: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001feca7 = t577;
    *(uint8_t*)0x7fff001feca6 = t578;
    *(uint8_t*)0x7fff001feca5 = t579;
    *(uint8_t*)0x7fff001feca4 = t580;
    *(uint8_t*)0x7fff001feca3 = t581;
    *(uint8_t*)0x7fff001feca2 = t582;
    *(uint8_t*)0x7fff001feca1 = t583;
    *(uint64_t*)0x7fff001feca0 = v6152;

    // 0x140591c79: mov byte ptr [rbp - 6], r11b
    *(uint8_t*)0x7fff001fee2a = t584;
    *(uint8_t*)0x7fff001fee2a = t584;

    // 0x140591cb6: cmp r8, rax
    *(bytes<0>*)<sym> = t585;

    // 0x140591cbd: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t586;
    *(uint8_t*)0x7fff001fee2c = t586;

    // 0x140591ced: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t587;
    *(uint8_t*)0x7fff001fed9e = t588;
    *(uint8_t*)0x7fff001fed9d = t589;
    *(uint8_t*)0x7fff001fed9c = t590;
    *(uint8_t*)0x7fff001fed9b = t591;
    *(uint8_t*)0x7fff001fed9a = t592;
    *(uint8_t*)0x7fff001fed99 = t593;
    *(uint64_t*)0x7fff001fed98 = v6303;

    // 0x140591d7f: movzx eax, r11b
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x140591d86: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6479;

    // 0x140591da5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t596;
    *(uint8_t*)0x7fff001fee1e = t597;
    *(uint8_t*)0x7fff001fee1d = t598;
    *(uint8_t*)0x7fff001fee1c = t599;
    *(uint8_t*)0x7fff001fee1b = t600;
    *(uint8_t*)0x7fff001fee1a = t601;
    *(uint8_t*)0x7fff001fee19 = t602;
    *(uint64_t*)0x7fff001fee18 = v6514;

    // 0x140591db9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6543;

    // 0x140591dce: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5cff912d2c4430d1;

    // 0x140591dd5: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140591e12: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb1144f0b04d2ddd5;

    // 0x140591e19: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140591e56: cmp r11, rax
    *(bytes<0>*)<sym> = 0x77cb7614cdcf22fa;

    // 0x140591e5c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140591e90: mov qword ptr [r11 + r12], rcx
    *(uint8_t*)0x7fff001feca7 = 0x20;
    *(uint8_t*)0x7fff001feca6 = 0x38;
    *(uint8_t*)0x7fff001feca5 = 0x69;
    *(uint8_t*)0x7fff001feca4 = 0xe2;
    *(uint8_t*)0x7fff001feca3 = 0x48;
    *(uint8_t*)0x7fff001feca2 = 0x8b;
    *(uint8_t*)0x7fff001feca1 = 0x60;
    *(uint64_t*)0x7fff001feca0 = v6769;

    // 0x140591e9e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xa9;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0x61;
    *(uint8_t*)0x7fff001fedbc = 0x1c;
    *(uint8_t*)0x7fff001fedbb = 0xe8;
    *(uint8_t*)0x7fff001fedba = 0x1b;
    *(uint8_t*)0x7fff001fedb9 = 0xf8;
    *(uint64_t*)0x7fff001fedb8 = v6797;

    // 0x140591ed0: mov eax, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x140591ede: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6898;

    // 0x140591ee9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v6920;

    // 0x140591f70: and esi, 0x54f99e0
    *(bytes<0>*)<sym> = t611;

    // 0x140591f78: cmp rcx, r11
    *(bytes<0>*)<sym> = t612;

    // 0x140591f7e: or eax, esi
    *(bytes<0>*)<sym> = t613;

    // 0x140591f80: cmp r11, rbx
    *(bytes<0>*)<sym> = t614;

    // 0x140591f92: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x20;
    *(uint8_t*)0x7fff001fedc6 = 0x38;
    *(uint8_t*)0x7fff001fedc5 = 0x69;
    *(uint8_t*)0x7fff001fedc4 = 0xe2;
    *(uint8_t*)0x7fff001fedc3 = 0x48;
    *(uint8_t*)0x7fff001fedc2 = 0x8b;
    *(uint8_t*)0x7fff001fedc1 = 0x60;
    *(uint64_t*)0x7fff001fedc0 = v7101;

    // 0x140591f9e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x20;
    *(uint8_t*)0x7fff001fede6 = 0x38;
    *(uint8_t*)0x7fff001fede5 = 0x69;
    *(uint8_t*)0x7fff001fede4 = 0xe2;
    *(uint8_t*)0x7fff001fede3 = 0x48;
    *(uint8_t*)0x7fff001fede2 = 0x8b;
    *(uint8_t*)0x7fff001fede1 = 0x60;
    *(uint64_t*)0x7fff001fede0 = v7116;

    // 0x140591fad: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0x38;
    *(uint8_t*)0x7fff001fedad = 0x69;
    *(uint8_t*)0x7fff001fedac = 0xe2;
    *(uint8_t*)0x7fff001fedab = 0x48;
    *(uint8_t*)0x7fff001fedaa = 0x8b;
    *(uint8_t*)0x7fff001feda9 = 0x60;
    *(uint64_t*)0x7fff001feda8 = v7131;

    // 0x140591fb4: adc r9d, 0
    *(bytes<0>*)<sym> = t615;

    // 0x140591fb8: sub r9d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x140591fbb: add r9d, 0x6a7ccf0
    *(bytes<0>*)<sym> = t617;

    // 0x140592047: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7374;

    // 0x140592073: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t618;
    *(uint8_t*)0x7fff001fed16 = t619;
    *(uint8_t*)0x7fff001fed15 = t620;
    *(uint8_t*)0x7fff001fed14 = t621;
    *(uint8_t*)0x7fff001fed13 = t622;
    *(uint8_t*)0x7fff001fed12 = t623;
    *(uint8_t*)0x7fff001fed11 = t624;
    *(uint64_t*)0x7fff001fed10 = v7439;

    // 0x140592084: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t625;
    *(uint8_t*)0x7fff001fedb6 = t626;
    *(uint8_t*)0x7fff001fedb5 = t627;
    *(uint8_t*)0x7fff001fedb4 = t628;
    *(uint8_t*)0x7fff001fedb3 = t629;
    *(uint8_t*)0x7fff001fedb2 = t630;
    *(uint8_t*)0x7fff001fedb1 = t631;
    *(uint64_t*)0x7fff001fedb0 = v7467;

    // 0x1405920ab: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7437;

    // 0x1405920b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t632;
    *(uint8_t*)0x7fff001fed76 = t633;
    *(uint8_t*)0x7fff001fed75 = t634;
    *(uint8_t*)0x7fff001fed74 = t635;
    *(uint8_t*)0x7fff001fed73 = t636;
    *(uint8_t*)0x7fff001fed72 = t637;
    *(uint8_t*)0x7fff001fed71 = t638;
    *(uint64_t*)0x7fff001fed70 = v7531;

    // 0x1405921ce: or eax, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x1405921d1: lea r9d, [r15 + r14]
    *(bytes<0>*)<sym> = t640;

    // 0x1405921d8: sub r9d, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1405921db: mov eax, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x1405921e4: and eax, r8d
    *(bytes<0>*)<sym> = t643;

    // 0x1405921e7: and ebx, r8d
    *(bytes<0>*)<sym> = t644;

    // 0x1405921ea: and r9d, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x1405921f4: mov edi, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1405921f6: and edi, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x140592200: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t648;

    // 0x140592204: or ecx, esi
    *(bytes<0>*)<sym> = t649;

    // 0x140592208: cmp eax, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x14059220f: cmp r9d, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x140592215: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t652;

    // 0x140592218: add r8d, edx
    *(bytes<0>*)<sym> = t653;

    // 0x14059221e: sub r8d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x140592221: sub r8d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x140592233: and ebx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x140592235: and r10d, eax
    *(bytes<0>*)<sym> = t657;

    // 0x14059223c: mov r8d, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x14059223f: and r8d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x140592242: mov dword ptr [rbp - 0xb8], r8d
    *(uint8_t*)0x7fff001fed7b = t660;
    *(uint8_t*)0x7fff001fed7a = t661;
    *(uint8_t*)0x7fff001fed79 = t662;
    *(uint32_t*)0x7fff001fed78 = v8064;

    // 0x14059224d: lea eax, [r15 + r14]
    *(bytes<0>*)<sym> = t663;

    // 0x140592251: or r14d, r15d
    *(bytes<0>*)<sym> = t664;

    // 0x140592257: cmp edi, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x140592272: mov qword ptr [r12 + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v8116;

    // 0x140592276: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t666;

    // 0x14059227c: add esi, edx
    *(bytes<0>*)<sym> = t667;

    // 0x140592280: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t668;

    // 0x14059228a: mov esi, edi
    *(bytes<0>*)<sym> = t669;

    // 0x14059228c: and esi, edx
    *(bytes<0>*)<sym> = t670;

    // 0x14059228e: or esi, r11d
    *(bytes<0>*)<sym> = t671;

    // 0x140592294: cmp r10d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x14059229b: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t652;

    // 0x14059229e: add ecx, edx
    *(bytes<0>*)<sym> = t673;

    // 0x1405922a0: neg ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1405922a5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t675;

    // 0x1405922bc: mov ebx, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x1405922bf: and ebx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1405922c1: or ebx, r12d
    *(bytes<0>*)<sym> = t678;

    // 0x1405922c4: add eax, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1405922ce: and r10d, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x1405922d1: sub eax, r14d
    *(bytes<0>*)<sym> = t681;

    // 0x1405922d4: sub eax, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x1405922d6: and ecx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1405922d8: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t684;
    *(uint8_t*)0x7fff001fed8a = t685;
    *(uint8_t*)0x7fff001fed89 = t686;
    *(uint32_t*)0x7fff001fed88 = v8303;

    // 0x1405922f5: mov edx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x1405922fd: cmp dword ptr [rbp - 0xb8], r10d
    *(bytes<0>*)<sym> = t688;

    // 0x140592311: add esi, r15d
    *(bytes<0>*)<sym> = t689;

    // 0x140592314: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t690;

    // 0x140592327: cmp dword ptr [rbp - 0xa8], r10d
    *(bytes<0>*)<sym> = t691;

    // 0x140592344: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t692;
    *(uint8_t*)0x7fff001fee1e = t693;
    *(uint8_t*)0x7fff001fee1d = t694;
    *(uint8_t*)0x7fff001fee1c = t695;
    *(uint8_t*)0x7fff001fee1b = t696;
    *(uint8_t*)0x7fff001fee1a = t697;
    *(uint8_t*)0x7fff001fee19 = t698;
    *(uint64_t*)0x7fff001fee18 = v8449;

    // 0x14059234f: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v8449;

    // 0x140592359: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v8475;

    // 0x140592364: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t706;
    *(uint8_t*)0x7fff001fee76 = t707;
    *(uint8_t*)0x7fff001fee75 = t708;
    *(uint8_t*)0x7fff001fee74 = t709;
    *(uint8_t*)0x7fff001fee73 = t710;
    *(uint8_t*)0x7fff001fee72 = t711;
    *(uint8_t*)0x7fff001fee71 = t712;
    *(uint64_t*)0x7fff001fee70 = v8488;

    // 0x140592368: mov qword ptr [rax + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7845;

    // 0x140592379: add ebx, r14d
    *(bytes<0>*)<sym> = t713;

    // 0x14059237c: neg ebx
    *(bytes<0>*)<sym> = t714;

    // 0x14059237e: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t715;

    // 0x14059238f: movzx eax, cl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x1405923b3: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t718;
    *(uint8_t*)0x7fff001fef2e = t719;
    *(uint8_t*)0x7fff001fef2d = t720;
    *(uint8_t*)0x7fff001fef2c = t721;
    *(uint8_t*)0x7fff001fef2b = t722;
    *(uint8_t*)0x7fff001fef2a = t723;
    *(uint8_t*)0x7fff001fef29 = t724;
    *(uint64_t*)0x7fff001fef28 = v8616;

    // 0x140592432: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t725;
    *(uint8_t*)0x7fff001fef36 = t726;
    *(uint8_t*)0x7fff001fef35 = t727;
    *(uint8_t*)0x7fff001fef34 = t728;
    *(uint8_t*)0x7fff001fef33 = t729;
    *(uint8_t*)0x7fff001fef32 = t730;
    *(uint8_t*)0x7fff001fef31 = t731;
    *(uint64_t*)0x7fff001fef30 = v8757;

    // 0x14059247e: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t732;
    *(uint8_t*)0x7fff001fef66 = t733;
    *(uint8_t*)0x7fff001fef65 = t734;
    *(uint8_t*)0x7fff001fef64 = t735;
    *(uint8_t*)0x7fff001fef63 = t736;
    *(uint8_t*)0x7fff001fef62 = t737;
    *(uint8_t*)0x7fff001fef61 = t738;
    *(uint64_t*)0x7fff001fef60 = v8822;

    // 0x1405924ad: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t739;
    *(uint8_t*)0x7fff001fef96 = t740;
    *(uint8_t*)0x7fff001fef95 = t741;
    *(uint8_t*)0x7fff001fef94 = t742;
    *(uint8_t*)0x7fff001fef93 = t743;
    *(uint8_t*)0x7fff001fef92 = t744;
    *(uint8_t*)0x7fff001fef91 = t745;
    *(uint64_t*)0x7fff001fef90 = v8884;

    // 0x1405924f4: mov eax, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t551;

    // 0x1405924fd: movzx eax, al
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x140592500: mov r15d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t546;

    // 0x140592507: and r15d, eax
    *(bytes<0>*)<sym> = t748;

    // 0x140592513: mov r12d, eax
    *(bytes<0>*)<sym> = t749;

    // 0x140592525: movzx eax, al
    *(bytes<0>*)<sym> = t750;
    *(bytes<0>*)<sym> = t751;

    // 0x14059253f: or r9d, r15d
    *(bytes<0>*)<sym> = t752;

    // 0x140592568: mov qword ptr [r13 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t753;
    *(uint8_t*)0x7fff001fefae = t754;
    *(uint8_t*)0x7fff001fefad = t755;
    *(uint8_t*)0x7fff001fefac = t756;
    *(uint8_t*)0x7fff001fefab = t757;
    *(uint8_t*)0x7fff001fefaa = t758;
    *(uint8_t*)0x7fff001fefa9 = t759;
    *(uint64_t*)0x7fff001fefa8 = v9130;

    // 0x14059256f: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t760;
    *(uint8_t*)0x7fff001fefa6 = t761;
    *(uint8_t*)0x7fff001fefa5 = t762;
    *(uint8_t*)0x7fff001fefa4 = t763;
    *(uint8_t*)0x7fff001fefa3 = t764;
    *(uint8_t*)0x7fff001fefa2 = t765;
    *(uint8_t*)0x7fff001fefa1 = t766;
    *(uint64_t*)0x7fff001fefa0 = v9122;

    // 0x14059260b: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v9327;

    // 0x1405926ac: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t774;
    *(uint8_t*)0x7fff001fefde = t775;
    *(uint8_t*)0x7fff001fefdd = t776;
    *(uint8_t*)0x7fff001fefdc = t777;
    *(uint8_t*)0x7fff001fefdb = t778;
    *(uint8_t*)0x7fff001fefda = t779;
    *(uint8_t*)0x7fff001fefd9 = t780;
    *(uint64_t*)0x7fff001fefd8 = v9504;

    // 0x1404906aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404906af;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t781;

    // 0x1404906b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404906bb;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t782;
    *(uint8_t*)0x7fff001feff6 = t783;
    *(uint8_t*)0x7fff001feff5 = t784;
    *(uint8_t*)0x7fff001feff4 = t785;
    *(uint8_t*)0x7fff001feff3 = t786;
    *(uint8_t*)0x7fff001feff2 = t787;
    *(uint8_t*)0x7fff001feff1 = t788;
    *(uint64_t*)0x7fff001feff0 = v9687;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t789;
    *(uint8_t*)0x7fff001fefee = t790;
    *(uint8_t*)0x7fff001fefed = t791;
    *(uint8_t*)0x7fff001fefec = t792;
    *(uint8_t*)0x7fff001fefeb = t793;
    *(uint8_t*)0x7fff001fefea = t794;
    *(uint8_t*)0x7fff001fefe9 = t795;
    *(uint64_t*)0x7fff001fefe8 = v9717;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc0e535472a237ee4: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t796;
    *(uint8_t*)0x155aa171f53f6fc = t796;

    // 0xc0e535472a237ee6: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t797;
    *(uint8_t*)0x155aa171f53f6fc = t797;

    // 0xc0e535472a237ee8: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t798;
    *(uint8_t*)0x155aa171f53f6fc = t798;

    // 0xc0e535472a237eea: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t799;
    *(uint8_t*)0x155aa171f53f6fc = t799;

    // 0xc0e535472a237eec: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t800;
    *(uint8_t*)0x155aa171f53f6fc = t800;

    // 0xc0e535472a237eee: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t801;
    *(uint8_t*)0x155aa171f53f6fc = t801;

    // 0xc0e535472a237ef0: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t802;
    *(uint8_t*)0x155aa171f53f6fc = t802;

    // 0xc0e535472a237ef2: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t803;
    *(uint8_t*)0x155aa171f53f6fc = t803;

    // 0xc0e535472a237ef4: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t804;
    *(uint8_t*)0x155aa171f53f6fc = t804;

    // 0xc0e535472a237ef6: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t805;
    *(uint8_t*)0x155aa171f53f6fc = t805;

    // 0xc0e535472a237ef8: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t806;
    *(uint8_t*)0x155aa171f53f6fc = t806;

    // 0xc0e535472a237efa: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t807;
    *(uint8_t*)0x155aa171f53f6fc = t807;

    // 0xc0e535472a237efc: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t808;
    *(uint8_t*)0x155aa171f53f6fc = t808;

    // 0xc0e535472a237efe: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t809;
    *(uint8_t*)0x155aa171f53f6fc = t809;

    // 0xc0e535472a237f00: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t810;
    *(uint8_t*)0x155aa171f53f6fc = t810;

    // 0xc0e535472a237f02: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t811;
    *(uint8_t*)0x155aa171f53f6fc = t811;

    // 0xc0e535472a237f04: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t812;
    *(uint8_t*)0x155aa171f53f6fc = t812;

    // 0xc0e535472a237f06: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t813;
    *(uint8_t*)0x155aa171f53f6fc = t813;

    // 0xc0e535472a237f08: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t814;
    *(uint8_t*)0x155aa171f53f6fc = t814;

    // 0xc0e535472a237f0a: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t815;
    *(uint8_t*)0x155aa171f53f6fc = t815;

    // 0xc0e535472a237f0c: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t816;
    *(uint8_t*)0x155aa171f53f6fc = t816;

    // 0xc0e535472a237f0e: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t817;
    *(uint8_t*)0x155aa171f53f6fc = t817;

    // 0xc0e535472a237f10: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t818;
    *(uint8_t*)0x155aa171f53f6fc = t818;

    // 0xc0e535472a237f12: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t819;
    *(uint8_t*)0x155aa171f53f6fc = t819;

    // 0xc0e535472a237f14: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t820;
    *(uint8_t*)0x155aa171f53f6fc = t820;

    // 0xc0e535472a237f16: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t821;
    *(uint8_t*)0x155aa171f53f6fc = t821;

    // 0xc0e535472a237f18: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t822;
    *(uint8_t*)0x155aa171f53f6fc = t822;

    // 0xc0e535472a237f1a: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t823;
    *(uint8_t*)0x155aa171f53f6fc = t823;

    // 0xc0e535472a237f1c: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t824;
    *(uint8_t*)0x155aa171f53f6fc = t824;

    // 0xc0e535472a237f1e: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t825;
    *(uint8_t*)0x155aa171f53f6fc = t825;

    // 0xc0e535472a237f20: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t826;
    *(uint8_t*)0x155aa171f53f6fc = t826;

    // 0xc0e535472a237f22: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t827;
    *(uint8_t*)0x155aa171f53f6fc = t827;

    // 0xc0e535472a237f24: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t828;
    *(uint8_t*)0x155aa171f53f6fc = t828;

    // 0xc0e535472a237f26: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t829;
    *(uint8_t*)0x155aa171f53f6fc = t829;

    // 0xc0e535472a237f28: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t830;
    *(uint8_t*)0x155aa171f53f6fc = t830;

    // 0xc0e535472a237f2a: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t831;
    *(uint8_t*)0x155aa171f53f6fc = t831;

    // 0xc0e535472a237f2c: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t832;
    *(uint8_t*)0x155aa171f53f6fc = t832;

    // 0xc0e535472a237f2e: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t833;
    *(uint8_t*)0x155aa171f53f6fc = t833;

    // 0xc0e535472a237f30: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t834;
    *(uint8_t*)0x155aa171f53f6fc = t834;

    // 0xc0e535472a237f32: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t835;
    *(uint8_t*)0x155aa171f53f6fc = t835;

    // 0xc0e535472a237f34: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t836;
    *(uint8_t*)0x155aa171f53f6fc = t836;

    // 0xc0e535472a237f36: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t837;
    *(uint8_t*)0x155aa171f53f6fc = t837;

    // 0xc0e535472a237f38: add byte ptr [rax], al
    *(uint8_t*)0x155aa171f53f6fc = t838;
    *(uint8_t*)0x155aa171f53f6fc = t838;
```
