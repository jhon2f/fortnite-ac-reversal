# Devirtualized pseudocode — chain driver_140488af5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140488af5` |
| seed | `0x7c006fb833358a2` |
| insns_emulated | `4000` |
| expected_insns | `1450` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x69db039ee1d80fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1374 |
| raw mem_writes | 6510 |
| stmts after lifting | 3046 |
| constant-only writes before fold | 1431 |
| constant-only writes after fold  | 1431 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 873 |
| CSE duplicate RHS avoided | 101 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa1c68a8bbb2491fe
   rdx = 0x69db039ee1d6dc8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x69db039ee1d8100
```

## CSE common sub-expressions

```
    t1 = (v4750 ^ v4746)
    t2 = (v4752 * v4746)
    t3 = (v4763 >> 0x3c)
    t4 = (v4772 >> 0x20)
    t5 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
    t6 = (v4790 ^ v4788)
    t7 = (v4794 * v4788)
    t8 = (v4805 >> 0x3c)
    t9 = (v4814 >> 0x20)
   t10 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t11 = (v4781 ^ v4759)
   t12 = (v4830 * v4746)
   t13 = (v4823 ^ v4801)
   t14 = (v4841 * v4788)
   t15 = (v4848 ^ v4837)
   t16 = (v4859 ^ v4852)
   t17 = (v4870 ^ v4868)
   t18 = (v4872 * v4868)
   t19 = (v4883 >> 0x3c)
   t20 = (v4892 >> 0x20)
   t21 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t22 = (v4901 ^ v4879)
   t23 = (v4908 * v4868)
   t24 = (v4915 ^ v4837)
   t25 = (v4926 ^ v4919)
   t26 = (v4928 | v4861)
   t27 = concat(0x0, ((v4953 == 1) ? 0x1 : 0x0))
   t28 = (v4977 ^ v4975)
   t29 = (v4979 * v4975)
   t30 = (v4990 >> 0x3c)
   t31 = (v4999 >> 0x20)
   t32 = (v5001 >> (zext<64>(extract<7:0>(v4992)) & 0x3f))
   t33 = (v5008 ^ v4986)
   t34 = (v5015 * v4975)
   t35 = (v5022 ^ v4837)
   t36 = (v5033 ^ v5026)
   t37 = concat(0x0, ((v5047 == 1) ? 0x1 : 0x0))
   t38 = (v5073 ^ v5069)
   t39 = (v5075 * v5069)
   t40 = (v5086 >> 0x3c)
   t41 = (v5095 >> 0x20)
   t42 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t43 = (v5104 ^ v5082)
   t44 = (v5143 * v5069)
   t45 = (v5156 ^ v5154)
   t46 = (v5158 * v5154)
   t47 = (v5169 >> 0x3c)
   t48 = (v5178 >> 0x20)
   t49 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
   t50 = (v5187 ^ v5165)
   t51 = (v5194 * v5154)
   t52 = zext<?>(v5205)
   t53 = zext<?>(v5208)
   t54 = (v5150 ^ v5201)
   t55 = (v5223 ^ v5216)
   t56 = concat(0x0, ((v5230 == 1) ? 0x1 : 0x0))
   t57 = (v5071 ^ v5255)
   t58 = (v5259 * v5255)
   t59 = (v5270 >> 0x3c)
   t60 = (v5279 >> 0x20)
   t61 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t62 = (v5288 ^ v5266)
   t63 = (v5318 * v5255)
   t64 = (v5325 ^ v5201)
   t65 = (v5336 ^ v5329)
   t66 = concat(0xeb4e7bd2edd075, ((v5343 == 1) ? 0x1 : 0x0))
   t67 = (v5364 ^ v5362)
   t68 = (v5366 * v5362)
   t69 = (v5377 >> 0x3c)
   t70 = (v5386 >> 0x20)
   t71 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t72 = (v5395 ^ v5373)
   t73 = (v5423 * v5362)
   t74 = (v5430 ^ v5201)
   t75 = zext<?>(v5441)
   t76 = concat(extract<63:8>(v5442), (((v5343 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)))
   t77 = (v5451 ^ v5434)
   t78 = concat(0x0, ((v5458 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5483)
   t80 = zext<?>(v5486)
   t81 = zext<?>(v5494)
   t82 = (v4738 * v5495)
   t83 = (v5502 + v5510)
   t84 = (v5516 - v4937)
   t85 = (v5532 + v5524)
   t86 = (v5566 + v5570)
   t87 = (v5558 - v5570)
   t88 = (v6195 ^ v6191)
   t89 = (v6197 * v6191)
   t90 = (v6208 >> 0x3c)
   t91 = (v6217 >> 0x20)
   t92 = (v6219 >> (zext<64>(extract<7:0>(v6210)) & 0x3f))
   t93 = (v6235 ^ v6233)
   t94 = (v6239 * v6233)
   t95 = (v6250 >> 0x3c)
   t96 = (v6259 >> 0x20)
   t97 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
   t98 = (v6226 ^ v6204)
   t99 = (v6275 * v6191)
  t100 = (v6268 ^ v6246)
  t101 = (v6286 * v6233)
  t102 = (v6282 ^ v6293)
  t103 = (v6304 ^ v6297)
  t104 = (v6315 ^ v6313)
  t105 = (v6317 * v6313)
  t106 = (v6328 >> 0x3c)
  t107 = (v6337 >> 0x20)
  t108 = (v6339 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
  t109 = (v6346 ^ v6324)
  t110 = (v6353 * v6313)
  t111 = (v6360 ^ v6293)
  t112 = (v6371 ^ v6364)
  t113 = (v6382 ^ v6380)
  t114 = (v6386 * v6380)
  t115 = (v6397 >> 0x3c)
  t116 = (v6406 >> 0x20)
  t117 = (v6408 >> (zext<64>(extract<7:0>(v6399)) & 0x3f))
  t118 = (v6373 | v6306)
  t119 = (v6415 ^ v6393)
  t120 = (v6429 * v6380)
  t121 = (v6436 ^ v6293)
  t122 = (v6447 ^ v6440)
  t123 = (v6449 | v6422)
  t124 = concat(0x0, ((v6508 == 1) ? 0x1 : 0x0))
  t125 = (v6518 ^ v6516)
  t126 = (v6520 * v6516)
  t127 = (v6531 >> 0x3c)
  t128 = (v6540 >> 0x20)
  t129 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
  t130 = (v6549 ^ v6527)
  t131 = (v6556 * v6516)
  t132 = (v6563 ^ v6293)
  t133 = (v6585 - v6183)
  t134 = (v6587 - v6492)
  t135 = (v6603 + v6595)
  t136 = zext<?>(v6615)
  t137 = zext<?>(v6634)
  t138 = (v6605 * v6616)
  t139 = (v6492 + v6653)
  t140 = (v6657 + v6183)
  t141 = (v6661 - v6659)
  t142 = (v6663 * v6635)
  t143 = (v6659 + v6671)
  t144 = (v6683 - v6675)
  t145 = (v6697 ^ v6693)
  t146 = (v6699 * v6693)
  t147 = (v6710 >> 0x3c)
  t148 = (v6719 >> 0x20)
  t149 = (v6721 >> (zext<64>(extract<7:0>(v6712)) & 0x3f))
  t150 = (v6737 ^ v6735)
  t151 = (v6739 * v6735)
  t152 = (v6750 >> 0x3c)
  t153 = (v6759 >> 0x20)
  t154 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t155 = (v6728 ^ v6706)
  t156 = (v6775 * v6693)
  t157 = (v6768 ^ v6746)
  t158 = (v6786 * v6735)
  t159 = (v6782 ^ v6793)
  t160 = (v6846 ^ v6844)
  t161 = (v6848 * v6844)
  t162 = (v6859 >> 0x3c)
  t163 = (v6868 >> 0x20)
  t164 = (v6870 >> (zext<64>(extract<7:0>(v6861)) & 0x3f))
  t165 = (v6877 ^ v6855)
  t166 = (v6884 * v6844)
  t167 = (v6891 ^ v6793)
  t168 = concat(extract<63:8>(v6746), ((v6910 == 1) ? 0x1 : 0x0))
  t169 = (v6920 ^ v6918)
  t170 = (v6922 * v6918)
  t171 = (v6933 >> 0x3c)
  t172 = (v6942 >> 0x20)
  t173 = (v6944 >> (zext<64>(extract<7:0>(v6935)) & 0x3f))
  t174 = (v6951 ^ v6929)
  t175 = (v6958 * v6918)
  t176 = (v6965 ^ v6793)
  t177 = concat(0xe4994938cd28a2, ((v6984 == 1) ? 0x1 : 0x0))
  t178 = (v6695 ^ v6992)
  t179 = (v6994 * v6992)
  t180 = (v7005 >> 0x3c)
  t181 = (v7014 >> 0x20)
  t182 = (v7016 >> (zext<64>(extract<7:0>(v7007)) & 0x3f))
  t183 = (v7023 ^ v7001)
  t184 = (v7030 * v6992)
  t185 = (v7037 ^ v6793)
  t186 = (v7041 - v6183)
  t187 = (v7048 - v6492)
  t188 = (v7056 - v6653)
  t189 = (v7064 - v6671)
  t190 = (v7072 - v6819)
  t191 = (v7088 + v7080)
  t192 = (v7098 + v6657)
  t193 = (v7106 + v6671)
  t194 = (v7114 + v6819)
  t195 = (v7130 + v7122)
  t196 = concat(extract<63:8>(v6746), (((v6910 == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v6746), ((((v6910 == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0)) & ((v6984 == 1) ? 0x1 : 0x0)))
  t198 = zext<?>(v7155)
  t199 = zext<?>(v7158)
  t200 = (v7090 * v7159)
  t201 = (v7132 + v7166)
  t202 = (v7211 * v7213)
  t203 = (v7228 | v7235)
  t204 = (v7255 * v7213)
  t205 = (v7263 * v7261)
  t206 = (v7265 + v7215)
  t207 = (v7257 * v7209)
  t208 = zext<?>(v7281)
  t209 = concat(extract<63:8>(v7282), (((v5047 == 1) ? 0x1 : 0x0) & v4972))
  t210 = zext<?>(v7291)
  t211 = concat(extract<63:8>(v7292), (((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)))
  t212 = concat(extract<63:8>(v7292), ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))
  t213 = zext<?>(v7308)
  t214 = concat(extract<63:8>(v7309), ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0))))
  t215 = concat(extract<63:8>(v7292), (((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)))
  t216 = zext<?>(v7326)
  t217 = zext<?>(v7329)
  t218 = concat(extract<63:8>(v7330), ((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))))
  t219 = (v7340 * v7213)
  t220 = (v7342 + v7277)
  t221 = concat(extract<63:8>(v7309), (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0))
  t222 = concat(extract<63:8>(v7330), (((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))) & 0x7))
  t223 = zext<?>(v7379)
  t224 = concat(extract<63:8>(v7380), ((((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0) - zext<?>(v7373)))
  t225 = zext<?>(v7390)
  t226 = concat(extract<63:8>(v7391), (extract<7:0>((v7382 * 0x8)) | (((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))) & 0x7)))
  t227 = concat(0xf06f23, (((~(v7402) & ~(v7406)) == 1) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v7391), ((extract<7:0>((v7382 * 0x8)) | (((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))) & 0x7)) & 0x3f))
  t229 = concat(0xf06f23, ((((~(v7402) & ~(v7406)) == 1) ? 0x1 : 0x0) << 0x6))
  t230 = concat(extract<63:8>(v7391), (((extract<7:0>((v7382 * 0x8)) | (((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))) & 0x7)) & 0x3f) - ((((~(v7402) & ~(v7406)) == 1) ? 0x1 : 0x0) << 0x6)))
  t231 = zext<?>(v7446)
  t232 = (v7453 | v7447)
  t233 = (v7467 * v7460)
  t234 = (v7469 + v7346)
  t235 = (v7473 * v7481)
  t236 = (v7269 + v7483)
  t237 = (v7346 + v7495)
  t238 = (v7497 - v7483)
  t239 = (v7277 - v7483)
  t240 = (v7261 * v7213)
  t241 = (v7513 + v7521)
  t242 = (v7487 + v7535)
  t243 = (v7525 - v7535)
  t244 = (v7547 * v7159)
  t245 = (v7555 + v7539)
  t246 = (v7584 - v7586)
  t247 = (v7614 * v7588)
  t248 = (v7625 - v7213)
  t249 = (v7637 | v7481)
  t250 = (v7653 | v7159)
  t251 = (v7660 | v7639)
  t252 = (v7627 * v7669)
  t253 = (v7678 + v7213)
  t254 = (v7705 + v7495)
  t255 = (v7758 | v7667)
  t256 = (v7765 | v7676)
  t257 = (v7717 * v7783)
  t258 = (v7803 + v7730)
  t259 = (v7826 - v7734)
  t260 = (v7828 * v7669)
  t261 = (v7836 + v7734)
  t262 = (v7902 * v7635)
  t263 = (v7910 + v7877)
  t264 = (v7926 - v7914)
  t265 = (v7938 + v7930)
  t266 = (v7940 * v7481)
  t267 = (v7948 + v7914)
  t268 = (v7924 + v7952)
  t269 = (v7968 | v7533)
  t270 = -(v7952)
  t271 = (v7977 * v7970)
  t272 = (v7985 + v7960)
  t273 = (v7621 + v7997)
  t274 = (0xfffffffffffffffe + v8040)
  t275 = (v8040 >> 0x28)
  t276 = (v8042 & v8051)
  t277 = zext<?>(v8070)
  t278 = (v8071 << 0x28)
  t279 = (v8079 | v8053)
  t280 = (v8093 * v8086)
  t281 = -(v8121)
  t282 = (v8143 | v7970)
  t283 = (v8135 * v8158)
  t284 = (v8165 + v8127)
  t285 = (v8741 & v8739)
  t286 = (v8759 * v8757)
  t287 = (v8761 - v8739)
  t288 = (v8779 | v8125)
  t289 = (v8788 - v8739)
  t290 = (v8790 - v8775)
  t291 = (v8798 * v8781)
  t292 = (v8806 + v8775)
  t293 = (v8739 + v8810)
  t294 = -(v8810)
  t295 = (v8826 * v7970)
  t296 = (v8834 + v8818)
  t297 = (v8866 - v8859)
  t298 = (v8876 + v8868)
  t299 = (v8878 * v7783)
  t300 = (v8892 + v8886)
  t301 = (v8921 * v8923)
  t302 = (v8944 * v8942)
  t303 = (v8946 + v8925)
  t304 = (v8938 * v8919)
  t305 = zext<?>(v8964)
  t306 = zext<?>(v8967)
  t307 = (v8968 << 0x13)
  t308 = (v8982 & 0xfffffffffff00000)
  t309 = (v8984 << 0x13)
  t310 = (v8991 | v8975)
  t311 = (v9005 & v8998)
  t312 = (v8998 + v9014)
  t313 = (v8998 & v9014)
  t314 = (v9016 - v9018)
  t315 = (v9035 >> 0x28)
  t316 = zext<?>(v9044)
  t317 = (v8962 >> 0x15)
  t318 = zext<?>(v9059)
  t319 = zext<?>(v9067)
  t320 = (v9075 * v8923)
  t321 = (v9077 + v8958)
  t322 = (v9089 & v9091)
  t323 = (v9025 & v9091)
  t324 = (v9014 >> 0x28)
  t325 = zext<?>(v9122)
  t326 = zext<?>(v9131)
  t327 = zext<?>(v9134)
  t328 = zext<?>(v9150)
  t329 = (v9027 & v9091)
  t330 = zext<?>(v9174)
  t331 = (v9175 << 0x28)
  t332 = (v9183 | v9159)
  t333 = (v9197 * v9190)
  t334 = (v8923 * v9203)
  t335 = (v9199 + v9081)
  t336 = (v8958 - v9217)
  t337 = (v9221 + v9205)
  t338 = (v9249 * v9251)
  t339 = (v9241 - v9253)
  t340 = (v9257 - v9217)
  t341 = (v9217 + v8950)
  t342 = (v9229 - v9253)
  t343 = (v9273 + v9253)
  t344 = (v9281 - v9297)
  t345 = (v9289 + v9297)
  t346 = (v9301 * v9317)
  t347 = (v9309 + v9319)
  t348 = (v9333 | v9317)
  t349 = (v9340 | v9251)
  t350 = (v9347 * v9356)
  t351 = concat(0xbab573d2ba5137, ((v6910 == 1) ? 0x1 : 0x0))
  t352 = concat(0xbab573d2ba5137, (((v6910 == 1) ? 0x1 : 0x0) & ((v6984 == 1) ? 0x1 : 0x0)))
  t353 = concat(0xbab573d2ba5137, ((((v6910 == 1) ? 0x1 : 0x0) & ((v6984 == 1) ? 0x1 : 0x0)) & ((v6838 == 1) ? 0x1 : 0x0)))
  t354 = zext<?>(v9433)
  t355 = zext<?>(v9438)
  t356 = zext<?>(v9446)
  t357 = concat(0x0, ((v6508 == 0) ? 0x1 : 0x0))
  t358 = (v9472 | v4948)
  t359 = concat(0x0, ((v9479 == 0) ? 0x1 : 0x0))
  t360 = (v9483 | v5225)
  t361 = (v9485 | v5453)
  t362 = concat(0x0, ((v9504 == 0) ? 0x1 : 0x0))
  t363 = zext<?>(v9662)
  t364 = zext<?>(v9678)
  t365 = zext<?>(v9681)
  t366 = zext<?>(v9689)
  t367 = (v9690 * v9400)
  t368 = extract<127:64>((zext<?>(v9690) * 0x9143c19f0f90dc22))
  t369 = (v9701 + v4145)
  t370 = ((v9706 + v4164) + zext<?>(v9715))
  t371 = (v9753 * v9755)
  t372 = (v9761 | v9763)
  t373 = (v9765 * v9755)
  t374 = (v9778 * v9776)
  t375 = (v9780 + v9757)
  t376 = (v9792 * v9755)
  t377 = (v9794 + v3155)
  t378 = (v9772 * v9751)
  t379 = (v9755 * v9776)
  t380 = (v9798 + v9806)
  t381 = (v9810 + v9806)
  t382 = (v9784 + v9832)
  t383 = (v9822 - v9832)
  t384 = (v9844 * v9317)
  t385 = (v9852 + v9836)
  t386 = (v9915 - v9907)
  t387 = (v9925 + v9917)
  t388 = (v9927 * v9935)
  t389 = (v9937 + v9907)
  t390 = (v9949 - v9941)
  t391 = (v9941 + v2927)
  t392 = (v9967 + v9959)
  t393 = (v9951 * v9763)
  t394 = (v9969 + v9977)
  t395 = (v9935 * v10050)
  t396 = (v10050 - v10058)
  t397 = (v10072 + v10062)
  t398 = (v10074 * v9763)
  t399 = (v10062 - v10082)
  t400 = (v10094 + v10086)
  t401 = (v10086 - v10104)
  t402 = (v10116 + v10108)
  t403 = (v10118 * v9317)
  t404 = (v10146 + v10070)
  t405 = (v10154 + v10082)
  t406 = (v10162 + v10104)
  t407 = (v10170 + v10126)
  t408 = (v10186 + v10178)
  t409 = (v10188 + v9508)
  t410 = zext<?>(v10284)
  t411 = (v10287 << 0x2c)
  t412 = (v10341 | v10343)
  t413 = (v10359 * v10357)
  t414 = (v10365 >> 0x20)
  t415 = (v10374 >> 0x3c)
  t416 = (v10367 >> (zext<64>(extract<7:0>(v10376)) & 0x3f))
  t417 = (v10383 ^ v10361)
  t418 = (v10390 * v10357)
  t419 = (v10397 ^ v10350)
  t420 = concat(extract<63:8>(v10280), vip_ctx_208)
  t421 = (v10412 * v10401)
  t422 = (v10418 ^ v10350)
  t423 = (v10420 ^ v10414)
  t424 = (v10434 * v10401)
  t425 = (v10440 - v10436)
  t426 = extract<63:56>(v2048)
  t427 = extract<55:48>(v2048)
  t428 = extract<47:40>(v2048)
  t429 = extract<39:32>(v2048)
  t430 = extract<31:24>(v2048)
  t431 = extract<23:16>(v2048)
  t432 = extract<15:8>(v2048)
  t433 = extract<63:56>(v2050)
  t434 = extract<55:48>(v2050)
  t435 = extract<47:40>(v2050)
  t436 = extract<39:32>(v2050)
  t437 = extract<31:24>(v2050)
  t438 = extract<23:16>(v2050)
  t439 = extract<15:8>(v2050)
  t440 = extract<63:56>(v2054)
  t441 = extract<55:48>(v2054)
  t442 = extract<47:40>(v2054)
  t443 = extract<39:32>(v2054)
  t444 = extract<31:24>(v2054)
  t445 = extract<23:16>(v2054)
  t446 = extract<15:8>(v2054)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2056)
  t455 = extract<55:48>(v2056)
  t456 = extract<47:40>(v2056)
  t457 = extract<39:32>(v2056)
  t458 = extract<31:24>(v2056)
  t459 = extract<23:16>(v2056)
  t460 = extract<15:8>(v2056)
  t461 = extract<63:56>(v2051)
  t462 = extract<55:48>(v2051)
  t463 = extract<47:40>(v2051)
  t464 = extract<39:32>(v2051)
  t465 = extract<31:24>(v2051)
  t466 = extract<23:16>(v2051)
  t467 = extract<15:8>(v2051)
  t468 = extract<63:56>(v2053)
  t469 = extract<55:48>(v2053)
  t470 = extract<47:40>(v2053)
  t471 = extract<39:32>(v2053)
  t472 = extract<31:24>(v2053)
  t473 = extract<23:16>(v2053)
  t474 = extract<15:8>(v2053)
  t475 = extract<63:56>(v2055)
  t476 = extract<55:48>(v2055)
  t477 = extract<47:40>(v2055)
  t478 = extract<39:32>(v2055)
  t479 = extract<31:24>(v2055)
  t480 = extract<23:16>(v2055)
  t481 = extract<15:8>(v2055)
  t482 = extract<63:56>(v2057)
  t483 = extract<55:48>(v2057)
  t484 = extract<47:40>(v2057)
  t485 = extract<39:32>(v2057)
  t486 = extract<31:24>(v2057)
  t487 = extract<23:16>(v2057)
  t488 = extract<15:8>(v2057)
  t489 = extract<63:56>(v2403)
  t490 = extract<55:48>(v2403)
  t491 = extract<47:40>(v2403)
  t492 = extract<39:32>(v2403)
  t493 = extract<31:24>(v2403)
  t494 = extract<23:16>(v2403)
  t495 = extract<15:8>(v2403)
  t496 = extract<63:56>(v2059)
  t497 = extract<55:48>(v2059)
  t498 = extract<47:40>(v2059)
  t499 = extract<39:32>(v2059)
  t500 = extract<31:24>(v2059)
  t501 = extract<23:16>(v2059)
  t502 = extract<15:8>(v2059)
  t503 = extract<63:56>(v2049)
  t504 = extract<55:48>(v2049)
  t505 = extract<47:40>(v2049)
  t506 = extract<39:32>(v2049)
  t507 = extract<31:24>(v2049)
  t508 = extract<23:16>(v2049)
  t509 = extract<15:8>(v2049)
  t510 = extract<63:56>(v2999)
  t511 = extract<55:48>(v2999)
  t512 = extract<47:40>(v2999)
  t513 = extract<39:32>(v2999)
  t514 = extract<31:24>(v2999)
  t515 = extract<23:16>(v2999)
  t516 = extract<15:8>(v2999)
  t517 = extract<63:56>(v3012)
  t518 = extract<55:48>(v3012)
  t519 = extract<47:40>(v3012)
  t520 = extract<39:32>(v3012)
  t521 = extract<31:24>(v3012)
  t522 = extract<23:16>(v3012)
  t523 = extract<15:8>(v3012)
  t524 = extract<63:56>(v3038)
  t525 = extract<55:48>(v3038)
  t526 = extract<47:40>(v3038)
  t527 = extract<39:32>(v3038)
  t528 = extract<31:24>(v3038)
  t529 = extract<23:16>(v3038)
  t530 = extract<15:8>(v3038)
  t531 = extract<63:56>(v3051)
  t532 = extract<55:48>(v3051)
  t533 = extract<47:40>(v3051)
  t534 = extract<39:32>(v3051)
  t535 = extract<31:24>(v3051)
  t536 = extract<23:16>(v3051)
  t537 = extract<15:8>(v3051)
  t538 = extract<63:56>(v3077)
  t539 = extract<55:48>(v3077)
  t540 = extract<47:40>(v3077)
  t541 = extract<39:32>(v3077)
  t542 = extract<31:24>(v3077)
  t543 = extract<23:16>(v3077)
  t544 = extract<15:8>(v3077)
  t545 = extract<63:56>(v3103)
  t546 = extract<55:48>(v3103)
  t547 = extract<47:40>(v3103)
  t548 = extract<39:32>(v3103)
  t549 = extract<31:24>(v3103)
  t550 = extract<23:16>(v3103)
  t551 = extract<15:8>(v3103)
  t552 = extract<63:56>(v3116)
  t553 = extract<55:48>(v3116)
  t554 = extract<47:40>(v3116)
  t555 = extract<39:32>(v3116)
  t556 = extract<31:24>(v3116)
  t557 = extract<23:16>(v3116)
  t558 = extract<15:8>(v3116)
  t559 = extract<63:56>(v3129)
  t560 = extract<55:48>(v3129)
  t561 = extract<47:40>(v3129)
  t562 = extract<39:32>(v3129)
  t563 = extract<31:24>(v3129)
  t564 = extract<23:16>(v3129)
  t565 = extract<15:8>(v3129)
  t566 = extract<63:56>(v3142)
  t567 = extract<55:48>(v3142)
  t568 = extract<47:40>(v3142)
  t569 = extract<39:32>(v3142)
  t570 = extract<31:24>(v3142)
  t571 = extract<23:16>(v3142)
  t572 = extract<15:8>(v3142)
  t573 = extract<63:56>(v3155)
  t574 = extract<55:48>(v3155)
  t575 = extract<47:40>(v3155)
  t576 = extract<39:32>(v3155)
  t577 = extract<31:24>(v3155)
  t578 = extract<23:16>(v3155)
  t579 = extract<15:8>(v3155)
  t580 = extract<63:56>(v3194)
  t581 = extract<55:48>(v3194)
  t582 = extract<47:40>(v3194)
  t583 = extract<39:32>(v3194)
  t584 = extract<31:24>(v3194)
  t585 = extract<23:16>(v3194)
  t586 = extract<15:8>(v3194)
  t587 = extract<63:56>(v3643)
  t588 = extract<55:48>(v3643)
  t589 = extract<47:40>(v3643)
  t590 = extract<39:32>(v3643)
  t591 = extract<31:24>(v3643)
  t592 = extract<23:16>(v3643)
  t593 = extract<15:8>(v3643)
  t594 = extract<63:56>(v4948)
  t595 = extract<55:48>(v4948)
  t596 = extract<47:40>(v4948)
  t597 = extract<39:32>(v4948)
  t598 = extract<31:24>(v4948)
  t599 = extract<23:16>(v4948)
  t600 = extract<15:8>(v4948)
  t601 = ((v4953 == 1) ? 0x1 : 0x0)
  t602 = extract<31:0>(v4966)
  t603 = extract<63:56>(v5042)
  t604 = extract<55:48>(v5042)
  t605 = extract<47:40>(v5042)
  t606 = extract<39:32>(v5042)
  t607 = extract<31:24>(v5042)
  t608 = extract<23:16>(v5042)
  t609 = extract<15:8>(v5042)
  t610 = extract<31:0>(v5060)
  t611 = (v5205 & extract<31:0>(v5060))
  t612 = extract<63:56>(v5225)
  t613 = extract<55:48>(v5225)
  t614 = extract<47:40>(v5225)
  t615 = extract<39:32>(v5225)
  t616 = extract<31:24>(v5225)
  t617 = extract<23:16>(v5225)
  t618 = extract<15:8>(v5225)
  t619 = ((v5230 == 1) ? 0x1 : 0x0)
  t620 = extract<63:56>(v5338)
  t621 = extract<55:48>(v5338)
  t622 = extract<47:40>(v5338)
  t623 = extract<39:32>(v5338)
  t624 = extract<31:24>(v5338)
  t625 = extract<23:16>(v5338)
  t626 = extract<15:8>(v5338)
  t627 = ((v5343 == 1) ? 0x1 : 0x0)
  t628 = extract<31:0>(v5356)
  t629 = extract<63:56>(v5453)
  t630 = extract<55:48>(v5453)
  t631 = extract<47:40>(v5453)
  t632 = extract<39:32>(v5453)
  t633 = extract<31:24>(v5453)
  t634 = extract<23:16>(v5453)
  t635 = extract<15:8>(v5453)
  t636 = ((v5458 == 1) ? 0x1 : 0x0)
  t637 = extract<31:0>(v5473)
  t638 = (((v5343 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0))
  t639 = zext<?>(v5482)
  t640 = (v5483 & extract<31:0>(v5473))
  t641 = (v5486 | v5208)
  t642 = ((v6508 == 0) ? 0x1 : 0x0)
  t643 = extract<63:56>(v6567)
  t644 = extract<55:48>(v6567)
  t645 = extract<47:40>(v6567)
  t646 = extract<39:32>(v6567)
  t647 = extract<31:24>(v6567)
  t648 = extract<23:16>(v6567)
  t649 = extract<15:8>(v6567)
  t650 = (extract<31:0>(v6510) & 0x1)
  t651 = extract<63:56>(v6616)
  t652 = extract<55:48>(v6616)
  t653 = extract<47:40>(v6616)
  t654 = extract<39:32>(v6616)
  t655 = extract<31:24>(v6615)
  t656 = extract<23:16>(v6615)
  t657 = extract<15:8>(v6615)
  t658 = (v5494 & 0x1)
  t659 = extract<63:56>(v6635)
  t660 = extract<55:48>(v6635)
  t661 = extract<47:40>(v6635)
  t662 = extract<39:32>(v6635)
  t663 = extract<31:24>(v6634)
  t664 = extract<23:16>(v6634)
  t665 = extract<15:8>(v6634)
  t666 = (v6823 - v6830)
  t667 = (v6895 - v6902)
  t668 = ((v6910 == 1) ? 0x1 : 0x0)
  t669 = (v6969 - v6976)
  t670 = ((v6984 == 1) ? 0x1 : 0x0)
  t671 = ((((v6910 == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0)) & ((v6984 == 1) ? 0x1 : 0x0))
  t672 = zext<?>(v7154)
  t673 = (v7155 & 0x1)
  t674 = extract<63:56>(v7170)
  t675 = extract<55:48>(v7170)
  t676 = extract<47:40>(v7170)
  t677 = extract<39:32>(v7170)
  t678 = extract<31:24>(v7170)
  t679 = extract<23:16>(v7170)
  t680 = extract<15:8>(v7170)
  t681 = extract<63:56>(v7237)
  t682 = extract<55:48>(v7237)
  t683 = extract<47:40>(v7237)
  t684 = extract<39:32>(v7237)
  t685 = extract<31:24>(v7237)
  t686 = extract<23:16>(v7237)
  t687 = extract<15:8>(v7237)
  t688 = extract<31:0>(v7284)
  t689 = extract<31:0>(v7318)
  t690 = ((((v5047 == 1) ? 0x1 : 0x0) & v4972) - (((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)))
  t691 = ((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - (((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))) & 0x7))
  t692 = extract<31:0>(v7362)
  t693 = extract<31:0>((v7382 * 0x8))
  t694 = (((((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0) - zext<?>(v7373)) - (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0))
  t695 = (((extract<7:0>((v7382 * 0x8)) | (((((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)) + (((v5047 == 1) ? 0x1 : 0x0) & v4972)) - ((((v5047 == 1) ? 0x1 : 0x0) & v4972) & ((((v5458 == 1) ? 0x1 : 0x0) & ((v5230 == 1) ? 0x1 : 0x0)) & ((v5343 == 1) ? 0x1 : 0x0)))) & 0x7)) & 0x3f) - ((((~(v7402) & ~(v7406)) == 1) ? 0x1 : 0x0) << 0x6))
  t696 = zext<?>(v7445)
  t697 = extract<63:56>(v7559)
  t698 = extract<55:48>(v7559)
  t699 = extract<47:40>(v7559)
  t700 = extract<39:32>(v7559)
  t701 = extract<31:24>(v7559)
  t702 = extract<23:16>(v7559)
  t703 = extract<15:8>(v7559)
  t704 = extract<63:56>(v7682)
  t705 = extract<55:48>(v7682)
  t706 = extract<47:40>(v7682)
  t707 = extract<39:32>(v7682)
  t708 = extract<31:24>(v7682)
  t709 = extract<23:16>(v7682)
  t710 = extract<15:8>(v7682)
  t711 = extract<63:56>(v7667)
  t712 = extract<55:48>(v7667)
  t713 = extract<47:40>(v7667)
  t714 = extract<39:32>(v7667)
  t715 = extract<31:24>(v7158)
  t716 = extract<23:16>(v7158)
  t717 = extract<15:8>(v7158)
  t718 = extract<63:56>(v7783)
  t719 = extract<55:48>(v7783)
  t720 = extract<47:40>(v7783)
  t721 = extract<39:32>(v7783)
  t722 = extract<31:24>(v7783)
  t723 = extract<23:16>(v7783)
  t724 = extract<15:8>(v7783)
  t725 = extract<63:56>(v7807)
  t726 = extract<55:48>(v7807)
  t727 = extract<47:40>(v7807)
  t728 = extract<39:32>(v7807)
  t729 = extract<31:24>(v7807)
  t730 = extract<23:16>(v7807)
  t731 = extract<15:8>(v7807)
  t732 = extract<63:56>(v7840)
  t733 = extract<55:48>(v7840)
  t734 = extract<47:40>(v7840)
  t735 = extract<39:32>(v7840)
  t736 = extract<31:24>(v7840)
  t737 = extract<23:16>(v7840)
  t738 = extract<15:8>(v7840)
  t739 = extract<63:56>(v7999)
  t740 = extract<55:48>(v7999)
  t741 = extract<47:40>(v7999)
  t742 = extract<39:32>(v7999)
  t743 = extract<31:24>(v7999)
  t744 = extract<23:16>(v7999)
  t745 = extract<15:8>(v7999)
  t746 = (v8053 - v8060)
  t747 = ((extract<31:0>(v8044) + 0xffffffff) + zext<?>(v8064))
  t748 = extract<63:56>(v7801)
  t749 = extract<55:48>(v7801)
  t750 = extract<47:40>(v7801)
  t751 = extract<39:32>(v7801)
  t752 = extract<31:24>(v7801)
  t753 = extract<23:16>(v7801)
  t754 = extract<15:8>(v7801)
  t755 = extract<63:56>(v8169)
  t756 = extract<55:48>(v8169)
  t757 = extract<47:40>(v8169)
  t758 = extract<39:32>(v8169)
  t759 = extract<31:24>(v8169)
  t760 = extract<23:16>(v8169)
  t761 = extract<15:8>(v8169)
  t762 = extract<63:56>(v8838)
  t763 = extract<55:48>(v8838)
  t764 = extract<47:40>(v8838)
  t765 = extract<39:32>(v8838)
  t766 = extract<31:24>(v8838)
  t767 = extract<23:16>(v8838)
  t768 = extract<15:8>(v8838)
  t769 = extract<63:56>(v8900)
  t770 = extract<55:48>(v8900)
  t771 = extract<47:40>(v8900)
  t772 = extract<39:32>(v8900)
  t773 = extract<31:24>(v8900)
  t774 = extract<23:16>(v8900)
  t775 = extract<15:8>(v8900)
  t776 = extract<31:0>(v8962)
  t777 = (v8964 & 0xfffff)
  t778 = (extract<31:0>(v9037) << 0x13)
  t779 = (extract<31:0>(v9052) & 0x7ffff)
  t780 = (v9059 | v9044)
  t781 = (v9007 - v8975)
  t782 = (v9067 + zext<?>(v9116))
  t783 = extract<31:0>(v9107)
  t784 = (v9131 & v9122)
  t785 = (v9100 - v9093)
  t786 = ((v9122 + extract<31:0>(v9107)) + zext<?>(v9144))
  t787 = (v9100 - v9159)
  t788 = (v9150 - (v9134 + zext<?>(v9168)))
  t789 = ((((v6910 == 1) ? 0x1 : 0x0) & ((v6984 == 1) ? 0x1 : 0x0)) & ((v6838 == 1) ? 0x1 : 0x0))
  t790 = zext<?>(v9432)
  t791 = (0x928ffdef | v9433)
  t792 = (v9438 & 0x1)
  t793 = extract<63:56>(v9508)
  t794 = extract<55:48>(v9508)
  t795 = extract<47:40>(v9508)
  t796 = extract<39:32>(v9508)
  t797 = extract<31:24>(v9508)
  t798 = extract<23:16>(v9508)
  t799 = extract<15:8>(v9508)
  t800 = extract<63:56>(v9521)
  t801 = extract<55:48>(v9521)
  t802 = extract<47:40>(v9521)
  t803 = extract<39:32>(v9521)
  t804 = extract<31:24>(v9521)
  t805 = extract<23:16>(v9521)
  t806 = extract<15:8>(v9521)
  t807 = extract<63:56>(v9534)
  t808 = extract<55:48>(v9534)
  t809 = extract<47:40>(v9534)
  t810 = extract<39:32>(v9534)
  t811 = extract<31:24>(v9534)
  t812 = extract<23:16>(v9534)
  t813 = extract<15:8>(v9534)
  t814 = extract<63:56>(v9547)
  t815 = extract<55:48>(v9547)
  t816 = extract<47:40>(v9547)
  t817 = extract<39:32>(v9547)
  t818 = extract<31:24>(v9547)
  t819 = extract<23:16>(v9547)
  t820 = extract<15:8>(v9547)
  t821 = extract<63:56>(v9560)
  t822 = extract<55:48>(v9560)
  t823 = extract<47:40>(v9560)
  t824 = extract<39:32>(v9560)
  t825 = extract<31:24>(v9560)
  t826 = extract<23:16>(v9560)
  t827 = extract<15:8>(v9560)
  t828 = extract<63:56>(v9573)
  t829 = extract<55:48>(v9573)
  t830 = extract<47:40>(v9573)
  t831 = extract<39:32>(v9573)
  t832 = extract<31:24>(v9573)
  t833 = extract<23:16>(v9573)
  t834 = extract<15:8>(v9573)
  t835 = extract<63:56>(v7989)
  t836 = extract<55:48>(v7989)
  t837 = extract<47:40>(v7989)
  t838 = extract<39:32>(v7989)
  t839 = extract<31:24>(v7989)
  t840 = extract<23:16>(v7989)
  t841 = extract<15:8>(v7989)
  t842 = extract<63:56>(v9597)
  t843 = extract<55:48>(v9597)
  t844 = extract<47:40>(v9597)
  t845 = extract<39:32>(v9597)
  t846 = extract<31:24>(v9597)
  t847 = extract<23:16>(v9597)
  t848 = extract<15:8>(v9597)
  t849 = extract<63:56>(v9610)
  t850 = extract<55:48>(v9610)
  t851 = extract<47:40>(v9610)
  t852 = extract<39:32>(v9610)
  t853 = extract<31:24>(v9610)
  t854 = extract<23:16>(v9610)
  t855 = extract<15:8>(v9610)
  t856 = extract<63:56>(v9623)
  t857 = extract<55:48>(v9623)
  t858 = extract<47:40>(v9623)
  t859 = extract<39:32>(v9623)
  t860 = extract<31:24>(v9623)
  t861 = extract<23:16>(v9623)
  t862 = extract<15:8>(v9623)
  t863 = extract<63:56>(v9323)
  t864 = extract<55:48>(v9323)
  t865 = extract<47:40>(v9323)
  t866 = extract<39:32>(v9323)
  t867 = extract<31:24>(v9323)
  t868 = extract<23:16>(v9323)
  t869 = extract<15:8>(v9323)
  t870 = extract<63:56>(v9368)
  t871 = extract<55:48>(v9368)
  t872 = extract<47:40>(v9368)
  t873 = extract<39:32>(v9368)
  t874 = extract<31:24>(v9368)
  t875 = extract<23:16>(v9368)
  t876 = extract<15:8>(v9368)
  t877 = (extract<31:0>(v9660) & extract<31:0>(v9481))
  t878 = zext<?>(v9677)
  t879 = (v9678 & v9662)
  t880 = (v9681 | v9446)
  t881 = extract<63:56>(v9721)
  t882 = extract<55:48>(v9721)
  t883 = extract<47:40>(v9721)
  t884 = extract<39:32>(v9721)
  t885 = extract<31:24>(v9721)
  t886 = extract<23:16>(v9721)
  t887 = extract<15:8>(v9721)
  t888 = extract<63:56>(v9713)
  t889 = extract<55:48>(v9713)
  t890 = extract<47:40>(v9713)
  t891 = extract<39:32>(v9713)
  t892 = extract<31:24>(v9713)
  t893 = extract<23:16>(v9713)
  t894 = extract<15:8>(v9713)
  t895 = extract<63:56>(v9856)
  t896 = extract<55:48>(v9856)
  t897 = extract<47:40>(v9856)
  t898 = extract<39:32>(v9856)
  t899 = extract<31:24>(v9856)
  t900 = extract<23:16>(v9856)
  t901 = extract<15:8>(v9856)
  t902 = extract<63:56>(v9981)
  t903 = extract<55:48>(v9981)
  t904 = extract<47:40>(v9981)
  t905 = extract<39:32>(v9981)
  t906 = extract<31:24>(v9981)
  t907 = extract<23:16>(v9981)
  t908 = extract<15:8>(v9981)
  t909 = concat(v9730, v9731, v9732, v9733, v9734, v9735, v9736, v9737, v9741, v9742, v9743, v9744, v9745, v9746, v9747, v9748)
  t910 = extract<63:56>(v10250)
  t911 = extract<55:48>(v10250)
  t912 = extract<47:40>(v10250)
  t913 = extract<39:32>(v10250)
  t914 = extract<31:24>(v10250)
  t915 = extract<23:16>(v10250)
  t916 = extract<15:8>(v10250)
  t917 = extract<63:56>(v10280)
  t918 = extract<55:48>(v10280)
  t919 = extract<47:40>(v10280)
  t920 = extract<39:32>(v10280)
  t921 = extract<31:24>(v10280)
  t922 = extract<23:16>(v10280)
  t923 = extract<15:8>(v10280)
  t924 = extract<7:0>(v10436)
  t925 = (0x2 * extract<7:0>(v10436))
  t926 = (0x3 * extract<7:0>(v10436))
  t927 = (0x4 * extract<7:0>(v10436))
  t928 = (0x5 * extract<7:0>(v10436))
  t929 = (0x6 * extract<7:0>(v10436))
  t930 = (0x7 * extract<7:0>(v10436))
  t931 = (0x8 * extract<7:0>(v10436))
  t932 = (0x9 * extract<7:0>(v10436))
  t933 = (0xa * extract<7:0>(v10436))
  t934 = (0xb * extract<7:0>(v10436))
  t935 = (0xc * extract<7:0>(v10436))
  t936 = (0xd * extract<7:0>(v10436))
  t937 = (0xe * extract<7:0>(v10436))
  t938 = (0xf * extract<7:0>(v10436))
  t939 = (0x10 * extract<7:0>(v10436))
  t940 = (0x11 * extract<7:0>(v10436))
  t941 = (0x12 * extract<7:0>(v10436))
  t942 = (0x13 * extract<7:0>(v10436))
  t943 = (0x14 * extract<7:0>(v10436))
  t944 = (0x15 * extract<7:0>(v10436))
  t945 = (0x16 * extract<7:0>(v10436))
  t946 = (0x17 * extract<7:0>(v10436))
  t947 = (0x18 * extract<7:0>(v10436))
  t948 = (0x19 * extract<7:0>(v10436))
  t949 = (0x1a * extract<7:0>(v10436))
  t950 = (0x1b * extract<7:0>(v10436))
  t951 = (0x1c * extract<7:0>(v10436))
  t952 = (0x1d * extract<7:0>(v10436))
  t953 = (0x1e * extract<7:0>(v10436))
  t954 = (0x1f * extract<7:0>(v10436))
  t955 = (0x20 * extract<7:0>(v10436))
  t956 = (0x21 * extract<7:0>(v10436))
  t957 = (0x22 * extract<7:0>(v10436))
  t958 = (0x23 * extract<7:0>(v10436))
  t959 = (0x24 * extract<7:0>(v10436))
  t960 = (0x25 * extract<7:0>(v10436))
  t961 = (0x26 * extract<7:0>(v10436))
  t962 = (0x27 * extract<7:0>(v10436))
  t963 = (0x28 * extract<7:0>(v10436))
  t964 = (0x29 * extract<7:0>(v10436))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014a566: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f34d46: mov rbp, rsp
    rbp = v2770;

    // 0x140f34d50: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140f34d58: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140f34d77: mov rdx, r9
    rdx = v2807;

    // 0x140f34db5: mov r10, rcx
    r10 = v2882;

    // 0x140f34dd2: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140f34df7: mov rdx, rdi
    rdx = v2957;

    // 0x140f34dfa: or rdx, r10
    rdx = v2884;

    // 0x140f34dfd: imul rsi, rdx
    rsi = v2827;

    // 0x140f34e07: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f34e10: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140f34e28: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140f34e34: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140f34e43: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140f34e52: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140f34e61: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f34e70: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x140f34e7f: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140f34e8e: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x140f34e9d: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140f34eac: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140f34ed9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140f34f03: mov rsi, r9
    rsi = v2807;

    // 0x140f34f16: imul rdi, rdx
    rdi = v3241;

    // 0x140f34f3b: mov rsi, r9
    rsi = v2807;

    // 0x140f34f4e: imul rdi, rdx
    rdi = v3303;

    // 0x140f34f73: mov rsi, r9
    rsi = v2807;

    // 0x140f34f86: imul rdi, rdx
    rdi = v3365;

    // 0x140f34fab: mov rsi, r9
    rsi = v2807;

    // 0x140f34fbe: imul rdi, rdx
    rdi = v3427;

    // 0x140f34fe3: mov rsi, r9
    rsi = v2807;

    // 0x140f34ff6: imul rdi, rdx
    rdi = v3489;

    // 0x140f3501b: mov rsi, r9
    rsi = v2807;

    // 0x140f3502e: imul rdi, rdx
    rdi = v3551;

    // 0x140f35053: mov rsi, r9
    rsi = v2807;

    // 0x140f35066: imul rdi, rdx
    rdi = v3613;

    // 0x140f3507a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3142;

    // 0x140f35092: mov rsi, r9
    rsi = v2807;

    // 0x140f350d3: imul rdi, rdx
    rdi = v3677;

    // 0x140f350e8: mov r8, qword ptr [rbp - 0x110]
    r8 = v3064;

    // 0x140f350f9: mov rdi, rcx
    rdi = v3767;

    // 0x140f3510c: imul rax, rdx
    rax = v3781;

    // 0x140f35120: mov rsi, r9
    rsi = v2807;

    // 0x140f35133: imul rdi, rdx
    rdi = v3822;

    // 0x140f3514e: mov rdi, r13
    rdi = v2792;

    // 0x140f35174: imul r15, qword ptr [rbp - 0x20]
    r15 = v3890;

    // 0x140f35189: mov r10, rdi
    r10 = v3929;

    // 0x140f351a6: mov r14, rdi
    r14 = v3950;

    // 0x140f351dd: mov rsi, r9
    rsi = v2807;

    // 0x140f351f0: imul r8, rdx
    r8 = v4027;

    // 0x140f35201: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2882;

    // 0x140f35205: imul r10, rcx
    r10 = v3937;

    // 0x140f3520d: imul rbx, rcx
    rbx = v3998;

    // 0x140f35225: mov rsi, r11
    rsi = v2794;

    // 0x140f35260: mov rdi, rsi
    rdi = v4116;

    // 0x140f35273: imul rsi, rdx
    rsi = v4204;

    // 0x140f352ad: mov r9, qword ptr [rbp - 0x88]
    r9 = v3090;

    // 0x140f352b4: mov r14, r9
    r14 = v4294;

    // 0x140f352b7: xor r14, r8
    r14 = v4292;

    // 0x140f352be: mov rcx, r14
    rcx = v4305;

    // 0x140f352c5: mov rdx, r14
    rdx = v4305;

    // 0x140f352f4: mov r14, r9
    r14 = v4294;

    // 0x140f352f7: mov r10, r9
    r10 = v4294;

    // 0x140f352fa: xor r14, r8
    r14 = v4366;

    // 0x140f35301: mov rcx, r14
    rcx = v4379;

    // 0x140f35308: mov rsi, r14
    rsi = v4379;

    // 0x140f3531c: mov r9, rsi
    r9 = v4415;

    // 0x140f3533f: mov r14, r10
    r14 = v4370;

    // 0x140f35342: xor r14, rdx
    r14 = v4457;

    // 0x140f35349: mov rcx, r14
    rcx = v4468;

    // 0x140f35350: mov r13, r14
    r13 = v4468;

    // 0x140f35364: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3695;

    // 0x140f35395: or rcx, r8
    rcx = v4437;

    // 0x140f353a5: mov r8, r10
    r8 = v4370;

    // 0x140f353a8: xor r8, rdx
    r8 = v4586;

    // 0x140f353af: mov rcx, r8
    rcx = v4597;

    // 0x140f353b6: mov r14, r8
    r14 = v4597;

    // 0x140f353ea: mov r9, rcx
    r9 = v4678;

    // 0x140f353fe: mov rax, rbx
    rax = v4243;

    // 0x140f35426: mov rax, qword ptr [rbp - 0x30]
    rax = v2999;

    // 0x140f3542a: mov r13, rax
    r13 = v4748;

    // 0x140f3542d: xor r13, r14
    r13 = t1;

    // 0x140f35430: imul r13, r14
    r13 = t2;

    // 0x140f35434: mov rcx, r13
    rcx = v4759;

    // 0x140f35437: shr rcx, 0x3c
    rcx = t3;

    // 0x140f3543b: mov rsi, r13
    rsi = v4759;

    // 0x140f3543e: shr rsi, 0x20
    rsi = t4;

    // 0x140f35442: shr rsi, cl
    rsi = t5;

    // 0x140f3544f: mov rdx, rax
    rdx = v4748;

    // 0x140f35452: mov rbx, rax
    rbx = v4748;

    // 0x140f35455: xor rdx, rdi
    rdx = t6;

    // 0x140f35458: imul rdx, rdi
    rdx = t7;

    // 0x140f3545c: mov rcx, rdx
    rcx = v4801;

    // 0x140f3545f: shr rcx, 0x3c
    rcx = t8;

    // 0x140f35463: mov rax, rdx
    rax = v4801;

    // 0x140f35466: shr rax, 0x20
    rax = t9;

    // 0x140f3546a: shr rax, cl
    rax = t10;

    // 0x140f3546d: xor rsi, r13
    rsi = t11;

    // 0x140f35470: imul rsi, r14
    rsi = t12;

    // 0x140f35474: xor rax, rdx
    rax = t13;

    // 0x140f35477: imul rax, rdi
    rax = t14;

    // 0x140f3547b: xor rax, rsi
    rax = t15;

    // 0x140f35488: xor rdx, rax
    rdx = t16;

    // 0x140f35495: mov rdi, rbx
    rdi = v4792;

    // 0x140f35498: xor rdi, rax
    rdi = t17;

    // 0x140f3549b: imul rdi, rax
    rdi = t18;

    // 0x140f3549f: mov rcx, rdi
    rcx = v4879;

    // 0x140f354a2: shr rcx, 0x3c
    rcx = t19;

    // 0x140f354a6: mov r14, rdi
    r14 = v4879;

    // 0x140f354a9: shr r14, 0x20
    r14 = t20;

    // 0x140f354ad: shr r14, cl
    r14 = t21;

    // 0x140f354b0: xor r14, rdi
    r14 = t22;

    // 0x140f354b3: imul r14, rax
    r14 = t23;

    // 0x140f354b7: xor r14, rsi
    r14 = t24;

    // 0x140f354c4: xor rax, r14
    rax = t25;

    // 0x140f354c7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4336;

    // 0x140f354ce: imul r13, r9
    r13 = v4935;

    // 0x140f354d5: or rax, rdx
    rax = t26;

    // 0x140f354df: sete r10b
    r10 = t27;

    // 0x140f354f1: mov rdx, rbx
    rdx = v4792;

    // 0x140f354f4: xor rdx, rax
    rdx = t28;

    // 0x140f354f7: imul rdx, rax
    rdx = t29;

    // 0x140f354fb: mov rcx, rdx
    rcx = v4986;

    // 0x140f354fe: shr rcx, 0x3c
    rcx = t30;

    // 0x140f35502: mov rdi, rdx
    rdi = v4986;

    // 0x140f35505: shr rdi, 0x20
    rdi = t31;

    // 0x140f35509: shr rdi, cl
    rdi = t32;

    // 0x140f3550c: xor rdi, rdx
    rdi = t33;

    // 0x140f3550f: imul rdi, rax
    rdi = t34;

    // 0x140f35513: xor rdi, rsi
    rdi = t35;

    // 0x140f35522: xor rax, rdi
    rax = t36;

    // 0x140f3552c: sete bl
    rbx = t37;

    // 0x140f3553f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3077;

    // 0x140f35546: mov rdx, rsi
    rdx = v5071;

    // 0x140f35549: xor rdx, rax
    rdx = t38;

    // 0x140f3554c: imul rdx, rax
    rdx = t39;

    // 0x140f35550: mov rcx, rdx
    rcx = v5082;

    // 0x140f35553: shr rcx, 0x3c
    rcx = t40;

    // 0x140f35557: mov r14, rdx
    r14 = v5082;

    // 0x140f3555a: shr r14, 0x20
    r14 = t41;

    // 0x140f3555e: shr r14, cl
    r14 = t42;

    // 0x140f3556b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3950;

    // 0x140f35572: mov r9, qword ptr [rbp - 0x80]
    r9 = v3842;

    // 0x140f3557a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4076;

    // 0x140f3557e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4095;

    // 0x140f35589: xor r14, rdx
    r14 = t43;

    // 0x140f3558c: imul r14, rax
    r14 = t44;

    // 0x140f3559a: mov rdx, rsi
    rdx = v5071;

    // 0x140f3559d: xor rdx, rax
    rdx = t45;

    // 0x140f355a0: imul rdx, rax
    rdx = t46;

    // 0x140f355a4: mov rcx, rdx
    rcx = v5165;

    // 0x140f355a7: shr rcx, 0x3c
    rcx = t47;

    // 0x140f355ab: mov r9, rdx
    r9 = v5165;

    // 0x140f355ae: shr r9, 0x20
    r9 = t48;

    // 0x140f355b2: shr r9, cl
    r9 = t49;

    // 0x140f355b5: xor r9, rdx
    r9 = t50;

    // 0x140f355b8: imul r9, rax
    r9 = t51;

    // 0x140f355bc: mov eax, r10d
    rax = t52;

    // 0x140f355bf: and eax, ebx
    rax = t53;

    // 0x140f355c1: xor r14, r9
    r14 = t54;

    // 0x140f355ce: xor rcx, r14
    rcx = t55;

    // 0x140f355eb: sete r10b
    r10 = t56;

    // 0x140f355fd: mov rbx, rsi
    rbx = v5071;

    // 0x140f35600: xor rsi, rdx
    rsi = t57;

    // 0x140f35603: imul rsi, rdx
    rsi = t58;

    // 0x140f35607: mov rcx, rsi
    rcx = v5266;

    // 0x140f3560a: shr rcx, 0x3c
    rcx = t59;

    // 0x140f3560e: mov rdi, rsi
    rdi = v5266;

    // 0x140f35611: shr rdi, 0x20
    rdi = t60;

    // 0x140f35615: shr rdi, cl
    rdi = t61;

    // 0x140f35622: mov r14, qword ptr [rbp - 0x58]
    r14 = v4047;

    // 0x140f3562b: xor rdi, rsi
    rdi = t62;

    // 0x140f3562e: imul rdi, rdx
    rdi = t63;

    // 0x140f35632: xor rdi, r9
    rdi = t64;

    // 0x140f3563f: xor rcx, rdi
    rcx = t65;

    // 0x140f35649: sete r14b
    r14 = t66;

    // 0x140f3565b: mov rsi, rbx
    rsi = v5257;

    // 0x140f3565e: xor rsi, rdx
    rsi = t67;

    // 0x140f35661: imul rsi, rdx
    rsi = t68;

    // 0x140f35665: mov rcx, rsi
    rcx = v5373;

    // 0x140f35668: shr rcx, 0x3c
    rcx = t69;

    // 0x140f3566c: mov rdi, rsi
    rdi = v5373;

    // 0x140f3566f: shr rdi, 0x20
    rdi = t70;

    // 0x140f35673: shr rdi, cl
    rdi = t71;

    // 0x140f35685: xor rdi, rsi
    rdi = t72;

    // 0x140f35688: imul rdi, rdx
    rdi = t73;

    // 0x140f3568c: xor rdi, r9
    rdi = t74;

    // 0x140f3568f: mov ecx, r14d
    rcx = t75;

    // 0x140f35692: and cl, r10b
    rcx = t76;

    // 0x140f3569f: xor rdx, rdi
    rdx = t77;

    // 0x140f356ae: sete dl
    rdx = t78;

    // 0x140f356b7: movzx ecx, cl
    rcx = t79;

    // 0x140f356ba: and ecx, edx
    rcx = t80;

    // 0x140f356bc: or ecx, eax
    rcx = t81;

    // 0x140f356c2: imul r12, rcx
    r12 = t82;

    // 0x140f356c6: mov r11, rcx
    r11 = v5495;

    // 0x140f356c9: add r8, r12
    r8 = t83;

    // 0x140f356cc: sub r8, r13
    r8 = t84;

    // 0x140f356d9: add rax, r8
    rax = t85;

    // 0x140f356ed: mov rcx, rdx
    rcx = v5546;

    // 0x140f356f0: mov rdi, rdx
    rdi = v5546;

    // 0x140f356fa: mov r14, qword ptr [rbp - 0x20]
    r14 = v2914;

    // 0x140f356fe: imul rax, r14
    rax = v5534;

    // 0x140f35702: add rdx, rax
    rdx = t86;

    // 0x140f35705: sub rcx, rax
    rcx = t87;

    // 0x140f35708: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5582;

    // 0x140f35729: mov rax, rdx
    rax = v5594;

    // 0x140f35741: mov r13, qword ptr [rbp - 0x40]
    r13 = v4678;

    // 0x140f35745: imul rcx, r13
    rcx = v5658;

    // 0x140f35756: mov rbx, rdi
    rbx = v5691;

    // 0x140f35763: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3090;

    // 0x140f3576a: mov rsi, rdi
    rsi = v5703;

    // 0x140f3576d: xor rsi, rax
    rsi = v5701;

    // 0x140f35774: mov rcx, rsi
    rcx = v5714;

    // 0x140f3577b: mov rdx, rsi
    rdx = v5714;

    // 0x140f35792: mov r8, rdi
    r8 = v5703;

    // 0x140f35795: mov r9, rdi
    r9 = v5703;

    // 0x140f35798: xor r8, rsi
    r8 = v5750;

    // 0x140f3579f: mov rcx, r8
    rcx = v5763;

    // 0x140f357a6: mov rdi, r8
    rdi = v5763;

    // 0x140f357c8: mov r8, r9
    r8 = v5754;

    // 0x140f357cb: mov r10, r9
    r10 = v5754;

    // 0x140f357ce: xor r8, rsi
    r8 = v5814;

    // 0x140f357d5: mov rcx, r8
    rcx = v5827;

    // 0x140f357dc: mov r9, r8
    r9 = v5827;

    // 0x140f35814: mov r8, r10
    r8 = v5818;

    // 0x140f35817: xor r8, rdi
    r8 = v5893;

    // 0x140f3581e: mov rcx, r8
    rcx = v5904;

    // 0x140f35825: mov r9, r8
    r9 = v5904;

    // 0x140f35846: imul rbx, r14
    rbx = v5699;

    // 0x140f35864: mov r8, r10
    r8 = v5818;

    // 0x140f35867: xor r8, rsi
    r8 = v5991;

    // 0x140f3586e: mov rcx, r8
    rcx = v6002;

    // 0x140f35875: mov r9, r8
    r9 = v6002;

    // 0x140f358a7: mov rsi, r10
    rsi = v5818;

    // 0x140f358aa: xor rsi, rdx
    rsi = v6068;

    // 0x140f358b1: mov rcx, rsi
    rcx = v6079;

    // 0x140f358b8: mov r9, rsi
    r9 = v6079;

    // 0x140f358df: mov rcx, r9
    rcx = v6137;

    // 0x140f358e2: sub rcx, rax
    rcx = v6159;

    // 0x140f358f2: imul rdx, r13
    rdx = v6171;

    // 0x140f358f6: add rdx, rax
    rdx = v6179;

    // 0x140f35903: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2999;

    // 0x140f35907: mov r8, rsi
    r8 = v6193;

    // 0x140f3590a: xor r8, rax
    r8 = t88;

    // 0x140f3590d: imul r8, rax
    r8 = t89;

    // 0x140f35911: mov rcx, r8
    rcx = v6204;

    // 0x140f35914: shr rcx, 0x3c
    rcx = t90;

    // 0x140f35918: mov rdi, r8
    rdi = v6204;

    // 0x140f3591b: shr rdi, 0x20
    rdi = t91;

    // 0x140f3591f: shr rdi, cl
    rdi = t92;

    // 0x140f3592c: mov r10, rsi
    r10 = v6193;

    // 0x140f3592f: mov rbx, rsi
    rbx = v6193;

    // 0x140f35932: xor r10, r9
    r10 = t93;

    // 0x140f35935: imul r10, r9
    r10 = t94;

    // 0x140f35939: mov rcx, r10
    rcx = v6246;

    // 0x140f3593c: shr rcx, 0x3c
    rcx = t95;

    // 0x140f35940: mov rsi, r10
    rsi = v6246;

    // 0x140f35943: shr rsi, 0x20
    rsi = t96;

    // 0x140f35947: shr rsi, cl
    rsi = t97;

    // 0x140f3594a: xor rdi, r8
    rdi = t98;

    // 0x140f3594d: imul rdi, rax
    rdi = t99;

    // 0x140f35951: xor rsi, r10
    rsi = t100;

    // 0x140f35954: imul rsi, r9
    rsi = t101;

    // 0x140f35958: xor rdi, rsi
    rdi = t102;

    // 0x140f35965: xor rax, rdi
    rax = t103;

    // 0x140f35972: mov r8, rbx
    r8 = v6237;

    // 0x140f35975: xor r8, rdi
    r8 = t104;

    // 0x140f35978: imul r8, rdi
    r8 = t105;

    // 0x140f3597c: mov rcx, r8
    rcx = v6324;

    // 0x140f3597f: shr rcx, 0x3c
    rcx = t106;

    // 0x140f35983: mov r9, r8
    r9 = v6324;

    // 0x140f35986: shr r9, 0x20
    r9 = t107;

    // 0x140f3598a: shr r9, cl
    r9 = t108;

    // 0x140f3598d: xor r9, r8
    r9 = t109;

    // 0x140f35990: imul r9, rdi
    r9 = t110;

    // 0x140f35994: xor r9, rsi
    r9 = t111;

    // 0x140f359a1: xor rdi, r9
    rdi = t112;

    // 0x140f359ae: mov r9, rbx
    r9 = v6237;

    // 0x140f359b1: mov r15, rbx
    r15 = v6237;

    // 0x140f359b4: xor r9, r8
    r9 = t113;

    // 0x140f359b7: imul r9, r8
    r9 = t114;

    // 0x140f359bb: mov rcx, r9
    rcx = v6393;

    // 0x140f359be: shr rcx, 0x3c
    rcx = t115;

    // 0x140f359c2: mov r10, r9
    r10 = v6393;

    // 0x140f359c5: shr r10, 0x20
    r10 = t116;

    // 0x140f359c9: shr r10, cl
    r10 = t117;

    // 0x140f359cc: or rdi, rax
    rdi = t118;

    // 0x140f359cf: xor r10, r9
    r10 = t119;

    // 0x140f359d2: imul r10, r8
    r10 = t120;

    // 0x140f359d6: xor r10, rsi
    r10 = t121;

    // 0x140f359e3: xor rcx, r10
    rcx = t122;

    // 0x140f359e6: mov r10, r14
    r10 = v5568;

    // 0x140f359ec: mov rax, qword ptr [rbp - 0x38]
    rax = v4192;

    // 0x140f35a08: imul rbx, r8
    rbx = v6471;

    // 0x140f35a0f: or rcx, rdi
    rcx = t123;

    // 0x140f35a12: sete r9b
    r9 = t124;

    // 0x140f35a24: mov r8, r15
    r8 = v6384;

    // 0x140f35a27: xor r8, rdi
    r8 = t125;

    // 0x140f35a2a: imul r8, rdi
    r8 = t126;

    // 0x140f35a2e: mov rcx, r8
    rcx = v6527;

    // 0x140f35a31: shr rcx, 0x3c
    rcx = t127;

    // 0x140f35a35: mov r14, r8
    r14 = v6527;

    // 0x140f35a38: shr r14, 0x20
    r14 = t128;

    // 0x140f35a3c: shr r14, cl
    r14 = t129;

    // 0x140f35a3f: xor r14, r8
    r14 = t130;

    // 0x140f35a42: imul r14, rdi
    r14 = t131;

    // 0x140f35a46: xor r14, rsi
    r14 = t132;

    // 0x140f35a50: mov rcx, r14
    rcx = v6567;

    // 0x140f35a53: sub rcx, rdx
    rcx = t133;

    // 0x140f35a56: sub rcx, rbx
    rcx = t134;

    // 0x140f35a63: add r8, rcx
    r8 = t135;

    // 0x140f35a66: mov rcx, r10
    rcx = v6456;

    // 0x140f35a69: and r9d, ecx
    r9 = t136;

    // 0x140f35a70: and r11d, ecx
    r11 = t137;

    // 0x140f35a77: imul r8, r9
    r8 = t138;

    // 0x140f35a7b: lea rsi, [rbx + r8]
    rsi = t139;

    // 0x140f35a7f: lea rcx, [rsi + rdx]
    rcx = t140;

    // 0x140f35a8d: sub rdi, rcx
    rdi = t141;

    // 0x140f35a90: imul rdi, r11
    rdi = t142;

    // 0x140f35a94: add rcx, rdi
    rcx = t143;

    // 0x140f35aa1: sub r9, rcx
    r9 = t144;

    // 0x140f35aae: mov rax, qword ptr [rbp - 0x90]
    rax = v3051;

    // 0x140f35ab5: mov r15, rax
    r15 = v6695;

    // 0x140f35ab8: xor r15, r14
    r15 = t145;

    // 0x140f35abb: imul r15, r14
    r15 = t146;

    // 0x140f35abf: mov rcx, r15
    rcx = v6706;

    // 0x140f35ac2: shr rcx, 0x3c
    rcx = t147;

    // 0x140f35ac6: mov r11, r15
    r11 = v6706;

    // 0x140f35ac9: shr r11, 0x20
    r11 = t148;

    // 0x140f35acd: shr r11, cl
    r11 = t149;

    // 0x140f35ada: mov r13, rax
    r13 = v6695;

    // 0x140f35add: xor r13, r12
    r13 = t150;

    // 0x140f35ae0: imul r13, r12
    r13 = t151;

    // 0x140f35ae4: mov rcx, r13
    rcx = v6746;

    // 0x140f35ae7: shr rcx, 0x3c
    rcx = t152;

    // 0x140f35aeb: mov r10, r13
    r10 = v6746;

    // 0x140f35aee: shr r10, 0x20
    r10 = t153;

    // 0x140f35af2: shr r10, cl
    r10 = t154;

    // 0x140f35af5: xor r11, r15
    r11 = t155;

    // 0x140f35af8: imul r11, r14
    r11 = t156;

    // 0x140f35afc: xor r10, r13
    r10 = t157;

    // 0x140f35aff: imul r10, r12
    r10 = t158;

    // 0x140f35b03: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2882;

    // 0x140f35b11: imul r9, rcx
    r9 = v6685;

    // 0x140f35b15: xor r11, r10
    r11 = t159;

    // 0x140f35b33: mov r14, rax
    r14 = v6695;

    // 0x140f35b36: xor r14, r11
    r14 = t160;

    // 0x140f35b39: imul r14, r11
    r14 = t161;

    // 0x140f35b3d: mov rcx, r14
    rcx = v6855;

    // 0x140f35b40: shr rcx, 0x3c
    rcx = t162;

    // 0x140f35b44: mov r15, r14
    r15 = v6855;

    // 0x140f35b47: shr r15, 0x20
    r15 = t163;

    // 0x140f35b4b: shr r15, cl
    r15 = t164;

    // 0x140f35b4e: xor r15, r14
    r15 = t165;

    // 0x140f35b51: imul r15, r11
    r15 = t166;

    // 0x140f35b55: xor r15, r10
    r15 = t167;

    // 0x140f35b65: sete r13b
    r13 = t168;

    // 0x140f35b77: mov r14, rax
    r14 = v6695;

    // 0x140f35b7a: xor r14, r11
    r14 = t169;

    // 0x140f35b7d: imul r14, r11
    r14 = t170;

    // 0x140f35b81: mov rcx, r14
    rcx = v6929;

    // 0x140f35b84: shr rcx, 0x3c
    rcx = t171;

    // 0x140f35b88: mov r15, r14
    r15 = v6929;

    // 0x140f35b8b: shr r15, 0x20
    r15 = t172;

    // 0x140f35b8f: shr r15, cl
    r15 = t173;

    // 0x140f35b92: xor r15, r14
    r15 = t174;

    // 0x140f35b95: imul r15, r11
    r15 = t175;

    // 0x140f35b99: xor r15, r10
    r15 = t176;

    // 0x140f35ba9: sete r12b
    r12 = t177;

    // 0x140f35bbb: xor rax, r11
    rax = t178;

    // 0x140f35bbe: imul rax, r11
    rax = t179;

    // 0x140f35bc2: mov rcx, rax
    rcx = v7001;

    // 0x140f35bc5: shr rcx, 0x3c
    rcx = t180;

    // 0x140f35bc9: mov r15, rax
    r15 = v7001;

    // 0x140f35bcc: shr r15, 0x20
    r15 = t181;

    // 0x140f35bd0: shr r15, cl
    r15 = t182;

    // 0x140f35bd3: xor r15, rax
    r15 = t183;

    // 0x140f35bd6: imul r15, r11
    r15 = t184;

    // 0x140f35bda: xor r15, r10
    r15 = t185;

    // 0x140f35bdd: sub r15, rdx
    r15 = t186;

    // 0x140f35be0: sub r15, rbx
    r15 = t187;

    // 0x140f35be3: sub r15, r8
    r15 = t188;

    // 0x140f35be6: sub r15, rdi
    r15 = t189;

    // 0x140f35be9: sub r15, r9
    r15 = t190;

    // 0x140f35bf6: add rax, r15
    rax = t191;

    // 0x140f35c00: add rdx, rsi
    rdx = t192;

    // 0x140f35c03: add rdx, rdi
    rdx = t193;

    // 0x140f35c06: add rdx, r9
    rdx = t194;

    // 0x140f35c13: add rsi, rdx
    rsi = t195;

    // 0x140f35c16: and r13b, byte ptr [rbp - 0x60]
    r13 = t196;

    // 0x140f35c1a: and r13b, r12b
    r13 = t197;

    // 0x140f35c1d: movzx r14d, r13b
    r14 = t198;

    // 0x140f35c21: and r14d, dword ptr [rbp - 0x48]
    r14 = t199;

    // 0x140f35c25: imul rax, r14
    rax = t200;

    // 0x140f35c29: add rsi, rax
    rsi = t201;

    // 0x140f35c33: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4661;

    // 0x140f35c37: or rdx, qword ptr [rbp - 0xa8]
    rdx = v4557;

    // 0x140f35c50: mov r9, qword ptr [rbp - 0x30]
    r9 = v2999;

    // 0x140f35c54: imul rsi, r9
    rsi = t202;

    // 0x140f35c58: mov rax, qword ptr [rbp - 0x68]
    rax = v4444;

    // 0x140f35c5c: or rax, qword ptr [rbp - 0x28]
    rax = v6479;

    // 0x140f35c60: or rax, rdx
    rax = v7221;

    // 0x140f35c63: mov r12, qword ptr [rbp - 0x58]
    r12 = v6616;

    // 0x140f35c67: or rax, r12
    rax = t203;

    // 0x140f35c71: mov r15, rax
    r15 = v7237;

    // 0x140f35c74: imul r15, r9
    r15 = t204;

    // 0x140f35c82: mov rax, r15
    rax = v7257;

    // 0x140f35c85: imul rax, rdx
    rax = t205;

    // 0x140f35c89: add rax, rsi
    rax = t206;

    // 0x140f35c8c: imul r15, rcx
    r15 = t207;

    // 0x140f35c90: mov esi, dword ptr [rbp - 0xa0]
    rsi = t208;

    // 0x140f35c96: and sil, byte ptr [rbp - 0x14]
    rsi = t209;

    // 0x140f35c9a: mov r8d, dword ptr [rbp - 0xcc]
    r8 = t210;

    // 0x140f35ca1: and r8b, byte ptr [rbp - 1]
    r8 = t211;

    // 0x140f35ca5: and r8b, byte ptr [rbp - 2]
    r8 = t212;

    // 0x140f35ca9: mov ecx, esi
    rcx = t213;

    // 0x140f35cab: and cl, r8b
    rcx = t214;

    // 0x140f35cae: add r8b, sil
    r8 = t215;

    // 0x140f35cb1: mov ebx, esi
    rbx = t216;

    // 0x140f35cb3: mov edi, r8d
    rdi = t217;

    // 0x140f35cb6: sub dil, cl
    rdi = t218;

    // 0x140f35cbd: imul rsi, r9
    rsi = t219;

    // 0x140f35cc1: add rsi, r15
    rsi = t220;

    // 0x140f35cc7: seta cl
    rcx = t221;

    // 0x140f35cca: and dil, 7
    rdi = t222;

    // 0x140f35cd1: mov r8d, ecx
    r8 = t223;

    // 0x140f35cd4: sbb r8b, 0
    r8 = t224;

    // 0x140f35cd8: lea ebx, [r8*8]
    rbx = t225;

    // 0x140f35ce0: or bl, dil
    rbx = t226;

    // 0x140f35ce6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5672;

    // 0x140f35ced: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5960;

    // 0x140f35cfa: seta cl
    rcx = t227;

    // 0x140f35cfd: and bl, 0x3f
    rbx = t228;

    // 0x140f35d00: shl cl, 6
    rcx = t229;

    // 0x140f35d03: sub bl, cl
    rbx = t230;

    // 0x140f35d05: movzx ecx, bl
    rcx = t231;

    // 0x140f35d0f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3695;

    // 0x140f35d16: or rdi, rcx
    rdi = t232;

    // 0x140f35d23: imul rcx, rdi
    rcx = t233;

    // 0x140f35d27: add rcx, rsi
    rcx = t234;

    // 0x140f35d2a: mov r10, qword ptr [rbp - 0x50]
    r10 = v6635;

    // 0x140f35d2e: imul rcx, r10
    rcx = t235;

    // 0x140f35d32: add rax, rcx
    rax = t236;

    // 0x140f35d35: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3038;

    // 0x140f35d3c: add rsi, r8
    rsi = t237;

    // 0x140f35d3f: sub rsi, rcx
    rsi = t238;

    // 0x140f35d42: sub r15, rcx
    r15 = t239;

    // 0x140f35d45: imul rdx, r9
    rdx = t240;

    // 0x140f35d49: add r15, rdx
    r15 = t241;

    // 0x140f35d4c: mov r13, qword ptr [rbp - 0x20]
    r13 = v6806;

    // 0x140f35d50: imul rsi, r13
    rsi = v7505;

    // 0x140f35d54: add rax, rsi
    rax = t242;

    // 0x140f35d57: sub r15, rsi
    r15 = t243;

    // 0x140f35d5a: imul r15, r14
    r15 = t244;

    // 0x140f35d5e: add r15, rax
    r15 = t245;

    // 0x140f35d65: mov r11, qword ptr [rbp - 0x38]
    r11 = v4192;

    // 0x140f35d6e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3012;

    // 0x140f35d75: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3025;

    // 0x140f35d7c: sub rcx, rsi
    rcx = t246;

    // 0x140f35d85: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2852;

    // 0x140f35d8c: or r15, rax
    r15 = v7598;

    // 0x140f35d8f: or r15, r14
    r15 = v7159;

    // 0x140f35d92: imul r15, rcx
    r15 = t247;

    // 0x140f35d96: mov rcx, rsi
    rcx = v7586;

    // 0x140f35d99: sub rcx, r9
    rcx = t248;

    // 0x140f35d9c: mov rbx, r12
    rbx = v7235;

    // 0x140f35d9f: mov rdx, r12
    rdx = v7235;

    // 0x140f35da2: or rdx, r10
    rdx = t249;

    // 0x140f35da5: or rax, qword ptr [rbp - 0x118]
    rax = v2957;

    // 0x140f35dac: or rax, r13
    rax = v7533;

    // 0x140f35daf: or rax, r14
    rax = t250;

    // 0x140f35db2: mov rsi, r14
    rsi = v7159;

    // 0x140f35db5: or rax, rdx
    rax = t251;

    // 0x140f35db8: mov r14, rdx
    r14 = v7639;

    // 0x140f35dbb: imul rcx, rax
    rcx = t252;

    // 0x140f35dbf: add rcx, r9
    rcx = t253;

    // 0x140f35dd0: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5594;

    // 0x140f35ddb: add rcx, r8
    rcx = t254;

    // 0x140f35dde: mov rdi, rcx
    rdi = v7709;

    // 0x140f35de1: mov r12, qword ptr [rbp - 0x10]
    r12 = v7191;

    // 0x140f35de5: or r12, qword ptr [rbp - 0x68]
    r12 = v4444;

    // 0x140f35df7: mov r8, rdx
    r8 = v7703;

    // 0x140f35dfa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6479;

    // 0x140f35dfe: mov r9, rdx
    r9 = v7736;

    // 0x140f35e0b: or r12, r9
    r12 = v7740;

    // 0x140f35e0e: or r12, rsi
    r12 = t255;

    // 0x140f35e18: or r12, r14
    r12 = t256;

    // 0x140f35e1f: mov r9, r14
    r9 = v7676;

    // 0x140f35e22: imul rdi, r12
    rdi = t257;

    // 0x140f35e26: add rdi, rcx
    rdi = t258;

    // 0x140f35e2d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3051;

    // 0x140f35e34: sub rcx, r8
    rcx = t259;

    // 0x140f35e37: imul rcx, rax
    rcx = t260;

    // 0x140f35e3b: add rcx, r8
    rcx = t261;

    // 0x140f35e4f: mov r8, qword ptr [rbp - 0x70]
    r8 = v2792;

    // 0x140f35e64: imul rcx, rdx
    rcx = v7869;

    // 0x140f35e68: mov rdi, rdx
    rdi = v7736;

    // 0x140f35e88: imul rdx, rbx
    rdx = t262;

    // 0x140f35e8c: add rdx, rcx
    rdx = t263;

    // 0x140f35e99: mov rcx, r8
    rcx = v7861;

    // 0x140f35ea0: sub rax, rdx
    rax = t264;

    // 0x140f35ead: add r12, rax
    r12 = t265;

    // 0x140f35eb0: imul r12, r10
    r12 = t266;

    // 0x140f35eb4: add r12, rdx
    r12 = t267;

    // 0x140f35eb7: add rcx, r12
    rcx = t268;

    // 0x140f35eba: mov r14, rsi
    r14 = v7667;

    // 0x140f35ebd: or r14, r13
    r14 = t269;

    // 0x140f35ec0: neg r12
    r12 = t270;

    // 0x140f35ec3: imul r12, r14
    r12 = t271;

    // 0x140f35ec7: add r12, rcx
    r12 = t272;

    // 0x140f35eca: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3025;

    // 0x140f35ed1: add r15, r11
    r15 = t273;

    // 0x140f35edb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4678;

    // 0x140f35edf: mov r10, qword ptr [rbp - 0x88]
    r10 = v3090;

    // 0x140f35ef8: add rax, r10
    rax = v8020;

    // 0x140f35efb: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3077;

    // 0x140f35f02: lea rdx, [r8 - 2]
    rdx = t274;

    // 0x140f35f06: shr r8, 0x28
    r8 = t275;

    // 0x140f35f14: and rdx, rsi
    rdx = t276;

    // 0x140f35f24: adc r8d, -1
    r8 = t277;

    // 0x140f35f28: shl r8, 0x28
    r8 = t278;

    // 0x140f35f2c: or r8, rdx
    r8 = t279;

    // 0x140f35f39: imul rdx, r8
    rdx = t280;

    // 0x140f35f4b: sub rdx, r10
    rdx = v8095;

    // 0x140f35f4e: add rdx, rsi
    rdx = v8105;

    // 0x140f35f51: imul rdx, rdi
    rdx = v8113;

    // 0x140f35f55: mov r15, rdi
    r15 = v7881;

    // 0x140f35f58: add rax, rdx
    rax = v8121;

    // 0x140f35f5b: sub rsi, rdx
    rsi = t281;

    // 0x140f35f5e: mov rcx, r9
    rcx = v7801;

    // 0x140f35f61: mov r13, r9
    r13 = v7801;

    // 0x140f35f6b: or rcx, r14
    rcx = t282;

    // 0x140f35f6e: imul rsi, rcx
    rsi = t283;

    // 0x140f35f72: add rsi, rax
    rsi = t284;

    // 0x140f35f7f: mov rcx, r11
    rcx = v7997;

    // 0x140f35f9a: mov r9, rcx
    r9 = v8190;

    // 0x140f36020: mov rsi, rdx
    rsi = v8459;

    // 0x140f3602a: mov rcx, rsi
    rcx = v8477;

    // 0x140f36031: mov r10, rsi
    r10 = v8477;

    // 0x140f36038: shr r10, cl
    r10 = v8492;

    // 0x140f3604c: mov rsi, rdx
    rsi = v8459;

    // 0x140f36056: mov rcx, rsi
    rcx = v8528;

    // 0x140f3605d: mov rdi, rsi
    rdi = v8528;

    // 0x140f3607b: mov r8, rdx
    r8 = v8459;

    // 0x140f36085: mov rcx, r8
    rcx = v8586;

    // 0x140f3608c: mov rax, r8
    rax = v8586;

    // 0x140f360be: mov rcx, rdx
    rcx = v8651;

    // 0x140f360c5: mov rdi, rdx
    rdi = v8651;

    // 0x140f360fe: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3103;

    // 0x140f3610c: and rax, rsi
    rax = t285;

    // 0x140f3610f: or rax, rdx
    rax = v8743;

    // 0x140f36112: mov rcx, rax
    rcx = v8750;

    // 0x140f3611f: imul rax, rcx
    rax = t286;

    // 0x140f36123: sub rax, rsi
    rax = t287;

    // 0x140f36126: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4678;

    // 0x140f3612a: imul rax, rdi
    rax = v8765;

    // 0x140f3612e: mov rcx, r13
    rcx = v8145;

    // 0x140f36131: or rcx, r15
    rcx = t288;

    // 0x140f36134: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3950;

    // 0x140f3613b: sub rdx, rsi
    rdx = t289;

    // 0x140f3613e: sub rdx, rax
    rdx = t290;

    // 0x140f36141: imul rdx, rcx
    rdx = t291;

    // 0x140f36145: add rdx, rax
    rdx = t292;

    // 0x140f36148: add rsi, rdx
    rsi = t293;

    // 0x140f3614b: neg rdx
    rdx = t294;

    // 0x140f3614e: imul rdx, r14
    rdx = t295;

    // 0x140f36152: add rdx, rsi
    rdx = t296;

    // 0x140f3616a: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3116;

    // 0x140f36171: sub rdx, rax
    rdx = t297;

    // 0x140f3617e: add rcx, rdx
    rcx = t298;

    // 0x140f36181: imul rcx, qword ptr [rbp - 0x10]
    rcx = t299;

    // 0x140f36193: add rdx, rcx
    rdx = t300;

    // 0x140f361a8: mov r14, qword ptr [rbp - 0x188]
    r14 = v3129;

    // 0x140f361af: imul rdx, r14
    rdx = t301;

    // 0x140f361b3: mov r11, qword ptr [rbp - 0x80]
    r11 = v6108;

    // 0x140f361b7: or r11, rdi
    r11 = v8773;

    // 0x140f361ba: imul r11, r14
    r11 = v8923;

    // 0x140f361c8: mov r10, r11
    r10 = v8938;

    // 0x140f361cb: imul r10, r15
    r10 = t302;

    // 0x140f361cf: add r10, rdx
    r10 = t303;

    // 0x140f361d2: imul r11, rcx
    r11 = t304;

    // 0x140f361d6: mov rax, qword ptr [rbp - 0x100]
    rax = v3012;

    // 0x140f361dd: mov ebx, eax
    rbx = t305;

    // 0x140f361df: and ebx, 0xfffff
    rbx = t306;

    // 0x140f361e5: shl rbx, 0x13
    rbx = t307;

    // 0x140f361e9: mov rcx, rax
    rcx = v8962;

    // 0x140f361ec: and rcx, 0xfffffffffff00000
    rcx = t308;

    // 0x140f361f3: shl rcx, 0x13
    rcx = t309;

    // 0x140f361f7: or rcx, rbx
    rcx = t310;

    // 0x140f36204: and r13, rcx
    r13 = t311;

    // 0x140f36207: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3194;

    // 0x140f3620e: lea r8, [rcx + rdi]
    r8 = t312;

    // 0x140f36212: and rcx, rdi
    rcx = t313;

    // 0x140f36215: mov r9, r8
    r9 = v9016;

    // 0x140f36218: sub r8, rcx
    r8 = t314;

    // 0x140f3621b: mov rcx, rax
    rcx = v8962;

    // 0x140f3621e: shr rcx, 0x28
    rcx = t315;

    // 0x140f36222: shl ecx, 0x13
    rcx = t316;

    // 0x140f36225: shr rax, 0x15
    rax = t317;

    // 0x140f36229: and eax, 0x7ffff
    rax = t318;

    // 0x140f3622e: or eax, ecx
    rax = t319;

    // 0x140f36234: imul rsi, r14
    rsi = t320;

    // 0x140f36238: add rsi, r11
    rsi = t321;

    // 0x140f3623b: mov rdx, rdi
    rdx = v9014;

    // 0x140f36248: and rdx, r15
    rdx = t322;

    // 0x140f3624b: and r9, r15
    r9 = t323;

    // 0x140f3624e: shr rdi, 0x28
    rdi = t324;

    // 0x140f36255: adc eax, 0
    rax = t325;

    // 0x140f36258: mov ebx, edi
    rbx = t326;

    // 0x140f3625a: and ebx, eax
    rbx = t327;

    // 0x140f3625f: adc eax, edi
    rax = t328;

    // 0x140f36261: and r8, r15
    r8 = t329;

    // 0x140f36267: sbb eax, ebx
    rax = t330;

    // 0x140f36269: shl rax, 0x28
    rax = t331;

    // 0x140f3626d: or rax, r8
    rax = t332;

    // 0x140f3627a: imul rbx, rax
    rbx = t333;

    // 0x140f36288: imul r14, rax
    r14 = t334;

    // 0x140f3628c: add rbx, rsi
    rbx = t335;

    // 0x140f3628f: imul rbx, qword ptr [rbp - 0x28]
    rbx = v9209;

    // 0x140f36294: sub r11, rbx
    r11 = t336;

    // 0x140f36297: add r11, r14
    r11 = t337;

    // 0x140f3629a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3090;

    // 0x140f362a3: add rax, rsi
    rax = v9081;

    // 0x140f362a6: mov rcx, r11
    rcx = v9229;

    // 0x140f362a9: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7801;

    // 0x140f362b0: imul rcx, rdx
    rcx = t338;

    // 0x140f362b4: sub rax, rcx
    rax = t339;

    // 0x140f362b7: sub rax, rbx
    rax = t340;

    // 0x140f362ba: add rbx, r10
    rbx = t341;

    // 0x140f362bd: sub r11, rcx
    r11 = t342;

    // 0x140f362c0: add rbx, rcx
    rbx = t343;

    // 0x140f362c3: imul rax, qword ptr [rbp - 0x20]
    rax = v9265;

    // 0x140f362c8: sub r11, rax
    r11 = t344;

    // 0x140f362cb: add rbx, rax
    rbx = t345;

    // 0x140f362ce: mov r14, qword ptr [rbp - 0x128]
    r14 = v7667;

    // 0x140f362d5: imul r11, r14
    r11 = t346;

    // 0x140f362d9: add rbx, r11
    rbx = t347;

    // 0x140f362dc: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7740;

    // 0x140f362e7: or r15, r14
    r15 = t348;

    // 0x140f362ea: or r15, rdx
    r15 = t349;

    // 0x140f362ed: mov rax, qword ptr [rbp - 0xf8]
    rax = v3142;

    // 0x140f362f4: sub rax, rdi
    rax = v9354;

    // 0x140f362f7: imul r15, rax
    r15 = t350;

    // 0x140f362fb: add r15, rdi
    r15 = v9364;

    // 0x140f362fe: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3181;

    // 0x140f36316: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3168;

    // 0x140f36330: mov al, byte ptr [rbp - 4]
    rax = t351;

    // 0x140f36333: and al, byte ptr [rbp - 3]
    rax = t352;

    // 0x140f36336: and al, byte ptr [rbp - 0x60]
    rax = t353;

    // 0x140f36339: movzx eax, al
    rax = t354;

    // 0x140f3633c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4192;

    // 0x140f36340: or esi, eax
    rsi = t355;

    // 0x140f36342: and esi, dword ptr [rbp - 0x48]
    rsi = t356;

    // 0x140f36345: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2957;

    // 0x140f3634e: or al, byte ptr [rbp - 5]
    rax = t357;

    // 0x140f36353: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5042;

    // 0x140f3635a: or rdx, qword ptr [rbp - 0xc0]
    rdx = t358;

    // 0x140f36361: setne cl
    rcx = t359;

    // 0x140f36364: mov r9, qword ptr [rbp - 0x168]
    r9 = v5338;

    // 0x140f3636b: or r9, qword ptr [rbp - 0xb8]
    r9 = t360;

    // 0x140f36374: or r9, qword ptr [rbp - 0x160]
    r9 = t361;

    // 0x140f3637b: mov r9, qword ptr [rbp - 0x178]
    r9 = v2673;

    // 0x140f36382: mov r13, qword ptr [rbp - 0x148]
    r13 = v7170;

    // 0x140f3638c: mov r11, qword ptr [rbp - 0x78]
    r11 = v7559;

    // 0x140f36394: mov r11, qword ptr [rbp - 0xc8]
    r11 = v7999;

    // 0x140f3639f: mov r11, qword ptr [rbp - 0x30]
    r11 = v7682;

    // 0x140f363a7: mov r11, qword ptr [rbp - 0x68]
    r11 = v7807;

    // 0x140f363af: mov r11, qword ptr [rbp - 0x90]
    r11 = v7840;

    // 0x140f363c4: mov r11, qword ptr [rbp - 0x70]
    r11 = v8169;

    // 0x140f363cf: mov r11, qword ptr [rbp - 0x98]
    r11 = v8838;

    // 0x140f363dd: mov r11, qword ptr [rbp - 0x10]
    r11 = v8900;

    // 0x140f363f6: mov r12, r9
    r12 = v9506;

    // 0x140f363f9: setne dl
    rdx = t362;

    // 0x140f363fc: and edx, ecx
    rdx = t363;

    // 0x140f363fe: or edx, edi
    rdx = t363;

    // 0x140f36400: movzx eax, al
    rax = t364;

    // 0x140f36403: and eax, edx
    rax = t365;

    // 0x140f36405: or eax, esi
    rax = t366;

    // 0x140f3640b: mul r10
    rax = t367;
    rdx = t368;

    // 0x140f3640e: or rdx, r8
    rdx = v9702;

    // 0x140f36411: add rax, qword ptr [rbp - 0xf0]
    rax = t369;

    // 0x140f36418: adc rdx, qword ptr [rbp - 0xe8]
    rdx = t370;

    // 0x140f3643b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3194;

    // 0x140f36442: imul rdx, rdi
    rdx = t371;

    // 0x140f36446: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7237;

    // 0x140f3644d: mov r9, qword ptr [rbp - 0x50]
    r9 = v6635;

    // 0x140f36451: or r8, r9
    r8 = t372;

    // 0x140f36454: imul r8, rdi
    r8 = t373;

    // 0x140f36462: mov rax, r8
    rax = v9772;

    // 0x140f36465: imul rax, rsi
    rax = t374;

    // 0x140f36469: add rax, rdx
    rax = t375;

    // 0x140f36470: imul rdx, rdi
    rdx = t376;

    // 0x140f36474: add rdx, qword ptr [rbp - 0x1b0]
    rdx = t377;

    // 0x140f3647b: imul r8, rcx
    r8 = t378;

    // 0x140f3647f: imul rdi, rsi
    rdi = t379;

    // 0x140f36483: add rdx, r8
    rdx = t380;

    // 0x140f36486: add rdi, r8
    rdi = t381;

    // 0x140f36489: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6806;

    // 0x140f3648d: imul rdx, rbx
    rdx = v9814;

    // 0x140f36491: add rax, rdx
    rax = t382;

    // 0x140f36494: sub rdi, rdx
    rdi = t383;

    // 0x140f36497: imul rdi, r14
    rdi = t384;

    // 0x140f3649b: add rdi, rax
    rdi = t385;

    // 0x140f364b7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4678;

    // 0x140f364bb: imul rax, rsi
    rax = v9877;

    // 0x140f364cc: mov r10, qword ptr [rbp - 0x28]
    r10 = v6479;

    // 0x140f364d0: imul rcx, r10
    rcx = v9893;

    // 0x140f364d7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6567;

    // 0x140f364de: sub rdx, rcx
    rdx = t386;

    // 0x140f364eb: add rax, rdx
    rax = t387;

    // 0x140f364ee: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6616;

    // 0x140f364f2: imul rax, rdi
    rax = t388;

    // 0x140f364f6: add rax, rcx
    rax = t389;

    // 0x140f36503: sub rcx, rax
    rcx = t390;

    // 0x140f36506: add rax, qword ptr [rbp - 0x120]
    rax = t391;

    // 0x140f36517: add rdx, rax
    rdx = t392;

    // 0x140f3651a: imul rcx, r9
    rcx = t393;

    // 0x140f3651e: add rdx, rcx
    rdx = t394;

    // 0x140f36533: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6108;

    // 0x140f36553: add rcx, rdx
    rcx = v10014;

    // 0x140f36556: imul rcx, rsi
    rcx = v10016;

    // 0x140f3656a: imul rsi, r10
    rsi = v10038;

    // 0x140f36571: imul rdi, rdx
    rdi = t395;

    // 0x140f36575: sub rdx, rdi
    rdx = t396;

    // 0x140f36578: mov r10, rdi
    r10 = v10058;

    // 0x140f36585: add rdi, rdx
    rdi = t397;

    // 0x140f36588: imul rdi, r9
    rdi = t398;

    // 0x140f3658c: sub rdx, rdi
    rdx = t399;

    // 0x140f36599: add r8, rdx
    r8 = t400;

    // 0x140f3659c: imul r8, rbx
    r8 = v10096;

    // 0x140f365a0: sub rdx, r8
    rdx = t401;

    // 0x140f365ad: add r9, rdx
    r9 = t402;

    // 0x140f365b0: imul r9, r14
    r9 = t403;

    // 0x140f365b4: add rax, qword ptr [rbp - 0x110]
    rax = v3064;

    // 0x140f365c1: add rax, r10
    rax = t404;

    // 0x140f365c4: add rax, rdi
    rax = t405;

    // 0x140f365c7: add rax, r8
    rax = t406;

    // 0x140f365ca: add rax, r9
    rax = t407;

    // 0x140f365d7: add rcx, rax
    rcx = t408;

    // 0x140f365da: add rcx, r13
    rcx = t409;

    // 0x140f365e4: pop rbp
    rbp = v2057;

    // 0x14038fef0: mov rsp, r12
    rsp = v9658;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9521;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9534;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9547;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9560;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9573;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9597;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9610;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9623;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9323;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9368;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t410;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9856;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401def6e: mov rax, rcx
    rax = v10230;

    // 0x1401def71: shl rdx, 0x2c
    rdx = t411;

    // 0x1401def75: or rax, rdx
    rax = t412;

    // 0x1401def82: mov r9, rax
    r9 = v10350;

    // 0x1401def85: imul r9, rdx
    r9 = t413;

    // 0x1401def89: mov r10, r9
    r10 = v10361;

    // 0x1401def8c: shr r10, 0x20
    r10 = t414;

    // 0x1401def90: mov rcx, r9
    rcx = v10361;

    // 0x1401def93: shr rcx, 0x3c
    rcx = t415;

    // 0x1401def97: shr r10, cl
    r10 = t416;

    // 0x1401def9a: xor r10, r9
    r10 = t417;

    // 0x1401def9d: imul r10, rdx
    r10 = t418;

    // 0x1401defa1: xor r10, rax
    r10 = t419;

    // 0x1401defa4: mov bl, byte ptr [r8 + 8]
    rbx = t420;

    // 0x1401defa8: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401defbb: imul rdx, r10
    rdx = t421;

    // 0x1401defc9: xor rcx, rax
    rcx = t422;

    // 0x1401defcc: xor rcx, rdx
    rcx = t423;

    // 0x1401defd9: imul rax, r10
    rax = t424;

    // 0x1401defe4: sub rdx, rax
    rdx = t425;

    // 0x1401defe7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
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
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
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
    *(uint8_t*)0x7fff001fee97 = t440;
    *(uint8_t*)0x7fff001fee96 = t441;
    *(uint8_t*)0x7fff001fee95 = t442;
    *(uint8_t*)0x7fff001fee94 = t443;
    *(uint8_t*)0x7fff001fee93 = t444;
    *(uint8_t*)0x7fff001fee92 = t445;
    *(uint8_t*)0x7fff001fee91 = t446;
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
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t454;
    *(uint8_t*)0x7fff001fee26 = t455;
    *(uint8_t*)0x7fff001fee25 = t456;
    *(uint8_t*)0x7fff001fee24 = t457;
    *(uint8_t*)0x7fff001fee23 = t458;
    *(uint8_t*)0x7fff001fee22 = t459;
    *(uint8_t*)0x7fff001fee21 = t460;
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
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t475;
    *(uint8_t*)0x7fff001fef46 = t476;
    *(uint8_t*)0x7fff001fef45 = t477;
    *(uint8_t*)0x7fff001fef44 = t478;
    *(uint8_t*)0x7fff001fef43 = t479;
    *(uint8_t*)0x7fff001fef42 = t480;
    *(uint8_t*)0x7fff001fef41 = t481;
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
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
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
    *(uint8_t*)0x7fff001fef97 = t489;
    *(uint8_t*)0x7fff001fef96 = t490;
    *(uint8_t*)0x7fff001fef95 = t491;
    *(uint8_t*)0x7fff001fef94 = t492;
    *(uint8_t*)0x7fff001fef93 = t493;
    *(uint8_t*)0x7fff001fef92 = t494;
    *(uint8_t*)0x7fff001fef91 = t495;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t496;
    *(uint8_t*)0x7fff001fef9e = t497;
    *(uint8_t*)0x7fff001fef9d = t498;
    *(uint8_t*)0x7fff001fef9c = t499;
    *(uint8_t*)0x7fff001fef9b = t500;
    *(uint8_t*)0x7fff001fef9a = t501;
    *(uint8_t*)0x7fff001fef99 = t502;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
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

    // 0x140488b0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014a577: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014a588: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f34d45: push rbp
    *(uint8_t*)0x7fff001fee37 = t482;
    *(uint8_t*)0x7fff001fee36 = t483;
    *(uint8_t*)0x7fff001fee35 = t484;
    *(uint8_t*)0x7fff001fee34 = t485;
    *(uint8_t*)0x7fff001fee33 = t486;
    *(uint8_t*)0x7fff001fee32 = t487;
    *(uint8_t*)0x7fff001fee31 = t488;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f34d96: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x32f670ffb1f33b4b;

    // 0x140f34d9c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2852;

    // 0x140f34daf: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x32f670ffb1f33b4c;

    // 0x140f34db8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2882;

    // 0x140f34dc8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9ebe21813e9589d0;

    // 0x140f34dce: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x140f34dd6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x98;
    *(uint8_t*)0x7fff001fed16 = 0x33;
    *(uint8_t*)0x7fff001fed15 = 0xa8;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0xa0;
    *(uint8_t*)0x7fff001fed12 = 0x71;
    *(uint8_t*)0x7fff001fed11 = 0x57;
    *(uint64_t*)0x7fff001fed10 = v2927;

    // 0x140f34de9: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9ebe21813e9589cf;

    // 0x140f34df0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2957;

    // 0x140f34e0c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t510;
    *(uint8_t*)0x7fff001fee06 = t511;
    *(uint8_t*)0x7fff001fee05 = t512;
    *(uint8_t*)0x7fff001fee04 = t513;
    *(uint8_t*)0x7fff001fee03 = t514;
    *(uint8_t*)0x7fff001fee02 = t515;
    *(uint8_t*)0x7fff001fee01 = t516;
    *(uint64_t*)0x7fff001fee00 = v2999;

    // 0x140f34e15: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t517;
    *(uint8_t*)0x7fff001fed36 = t518;
    *(uint8_t*)0x7fff001fed35 = t519;
    *(uint8_t*)0x7fff001fed34 = t520;
    *(uint8_t*)0x7fff001fed33 = t521;
    *(uint8_t*)0x7fff001fed32 = t522;
    *(uint8_t*)0x7fff001fed31 = t523;
    *(uint64_t*)0x7fff001fed30 = v3012;

    // 0x140f34e21: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3025;

    // 0x140f34e2d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t524;
    *(uint8_t*)0x7fff001fed86 = t525;
    *(uint8_t*)0x7fff001fed85 = t526;
    *(uint8_t*)0x7fff001fed84 = t527;
    *(uint8_t*)0x7fff001fed83 = t528;
    *(uint8_t*)0x7fff001fed82 = t529;
    *(uint8_t*)0x7fff001fed81 = t530;
    *(uint64_t*)0x7fff001fed80 = v3038;

    // 0x140f34e3c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t531;
    *(uint8_t*)0x7fff001feda6 = t532;
    *(uint8_t*)0x7fff001feda5 = t533;
    *(uint8_t*)0x7fff001feda4 = t534;
    *(uint8_t*)0x7fff001feda3 = t535;
    *(uint8_t*)0x7fff001feda2 = t536;
    *(uint8_t*)0x7fff001feda1 = t537;
    *(uint64_t*)0x7fff001feda0 = v3051;

    // 0x140f34e4b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3064;

    // 0x140f34e5a: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t538;
    *(uint8_t*)0x7fff001fed5e = t539;
    *(uint8_t*)0x7fff001fed5d = t540;
    *(uint8_t*)0x7fff001fed5c = t541;
    *(uint8_t*)0x7fff001fed5b = t542;
    *(uint8_t*)0x7fff001fed5a = t543;
    *(uint8_t*)0x7fff001fed59 = t544;
    *(uint64_t*)0x7fff001fed58 = v3077;

    // 0x140f34e69: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3090;

    // 0x140f34e78: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t545;
    *(uint8_t*)0x7fff001feca6 = t546;
    *(uint8_t*)0x7fff001feca5 = t547;
    *(uint8_t*)0x7fff001feca4 = t548;
    *(uint8_t*)0x7fff001feca3 = t549;
    *(uint8_t*)0x7fff001feca2 = t550;
    *(uint8_t*)0x7fff001feca1 = t551;
    *(uint64_t*)0x7fff001feca0 = v3103;

    // 0x140f34e87: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t552;
    *(uint8_t*)0x7fff001fec9e = t553;
    *(uint8_t*)0x7fff001fec9d = t554;
    *(uint8_t*)0x7fff001fec9c = t555;
    *(uint8_t*)0x7fff001fec9b = t556;
    *(uint8_t*)0x7fff001fec9a = t557;
    *(uint8_t*)0x7fff001fec99 = t558;
    *(uint64_t*)0x7fff001fec98 = v3116;

    // 0x140f34e96: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = t559;
    *(uint8_t*)0x7fff001fecae = t560;
    *(uint8_t*)0x7fff001fecad = t561;
    *(uint8_t*)0x7fff001fecac = t562;
    *(uint8_t*)0x7fff001fecab = t563;
    *(uint8_t*)0x7fff001fecaa = t564;
    *(uint8_t*)0x7fff001feca9 = t565;
    *(uint64_t*)0x7fff001feca8 = v3129;

    // 0x140f34ea5: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t566;
    *(uint8_t*)0x7fff001fed3e = t567;
    *(uint8_t*)0x7fff001fed3d = t568;
    *(uint8_t*)0x7fff001fed3c = t569;
    *(uint8_t*)0x7fff001fed3b = t570;
    *(uint8_t*)0x7fff001fed3a = t571;
    *(uint8_t*)0x7fff001fed39 = t572;
    *(uint64_t*)0x7fff001fed38 = v3142;

    // 0x140f34eb4: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t573;
    *(uint8_t*)0x7fff001fec86 = t574;
    *(uint8_t*)0x7fff001fec85 = t575;
    *(uint8_t*)0x7fff001fec84 = t576;
    *(uint8_t*)0x7fff001fec83 = t577;
    *(uint8_t*)0x7fff001fec82 = t578;
    *(uint8_t*)0x7fff001fec81 = t579;
    *(uint64_t*)0x7fff001fec80 = v3155;

    // 0x140f34ec3: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3168;

    // 0x140f34ed2: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3181;

    // 0x140f34ee1: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t580;
    *(uint8_t*)0x7fff001fed2e = t581;
    *(uint8_t*)0x7fff001fed2d = t582;
    *(uint8_t*)0x7fff001fed2c = t583;
    *(uint8_t*)0x7fff001fed2b = t584;
    *(uint8_t*)0x7fff001fed2a = t585;
    *(uint8_t*)0x7fff001fed29 = t586;
    *(uint64_t*)0x7fff001fed28 = v3194;

    // 0x140f34ef2: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fec67 = t552;
    *(uint8_t*)0x7fff001fec66 = t553;
    *(uint8_t*)0x7fff001fec65 = t554;
    *(uint8_t*)0x7fff001fec64 = t555;
    *(uint8_t*)0x7fff001fec63 = t556;
    *(uint8_t*)0x7fff001fec62 = t557;
    *(uint8_t*)0x7fff001fec61 = t558;
    *(uint64_t*)0x7fff001fec60 = v3116;

    // 0x140f34f2a: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fec67 = t524;
    *(uint8_t*)0x7fff001fec66 = t525;
    *(uint8_t*)0x7fff001fec65 = t526;
    *(uint8_t*)0x7fff001fec64 = t527;
    *(uint8_t*)0x7fff001fec63 = t528;
    *(uint8_t*)0x7fff001fec62 = t529;
    *(uint8_t*)0x7fff001fec61 = t530;
    *(uint64_t*)0x7fff001fec60 = v3038;

    // 0x140f34f62: mov qword ptr [rsi + rax], r15
    *(uint8_t*)0x7fff001fec67 = t545;
    *(uint8_t*)0x7fff001fec66 = t546;
    *(uint8_t*)0x7fff001fec65 = t547;
    *(uint8_t*)0x7fff001fec64 = t548;
    *(uint8_t*)0x7fff001fec63 = t549;
    *(uint8_t*)0x7fff001fec62 = t550;
    *(uint8_t*)0x7fff001fec61 = t551;
    *(uint64_t*)0x7fff001fec60 = v3103;

    // 0x140f34f9a: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fec60 = v3025;

    // 0x140f34fd2: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fec67 = t531;
    *(uint8_t*)0x7fff001fec66 = t532;
    *(uint8_t*)0x7fff001fec65 = t533;
    *(uint8_t*)0x7fff001fec64 = t534;
    *(uint8_t*)0x7fff001fec63 = t535;
    *(uint8_t*)0x7fff001fec62 = t536;
    *(uint8_t*)0x7fff001fec61 = t537;
    *(uint64_t*)0x7fff001fec60 = v3051;

    // 0x140f3500a: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fec67 = t573;
    *(uint8_t*)0x7fff001fec66 = t574;
    *(uint8_t*)0x7fff001fec65 = t575;
    *(uint8_t*)0x7fff001fec64 = t576;
    *(uint8_t*)0x7fff001fec63 = t577;
    *(uint8_t*)0x7fff001fec62 = t578;
    *(uint8_t*)0x7fff001fec61 = t579;
    *(uint64_t*)0x7fff001fec60 = v3155;

    // 0x140f35042: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001fec67 = t559;
    *(uint8_t*)0x7fff001fec66 = t560;
    *(uint8_t*)0x7fff001fec65 = t561;
    *(uint8_t*)0x7fff001fec64 = t562;
    *(uint8_t*)0x7fff001fec63 = t563;
    *(uint8_t*)0x7fff001fec62 = t564;
    *(uint8_t*)0x7fff001fec61 = t565;
    *(uint64_t*)0x7fff001fec60 = v3129;

    // 0x140f35081: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fec67 = t587;
    *(uint8_t*)0x7fff001fec66 = t588;
    *(uint8_t*)0x7fff001fec65 = t589;
    *(uint8_t*)0x7fff001fec64 = t590;
    *(uint8_t*)0x7fff001fec63 = t591;
    *(uint8_t*)0x7fff001fec62 = t592;
    *(uint8_t*)0x7fff001fec61 = t593;
    *(uint64_t*)0x7fff001fec60 = v3643;

    // 0x140f350b5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3695;

    // 0x140f350d7: mov qword ptr [rdi + rcx], rsi
    *(uint64_t*)0x7fff001fec60 = v3725;

    // 0x140f3513d: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3842;

    // 0x140f351a9: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3950;

    // 0x140f351fa: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4047;

    // 0x140f35209: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4076;

    // 0x140f35214: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v4095;

    // 0x140f3522b: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x5e;
    *(uint8_t*)0x7fff001fecb6 = 0x54;
    *(uint8_t*)0x7fff001fecb5 = 0x61;
    *(uint8_t*)0x7fff001fecb4 = 0x6a;
    *(uint8_t*)0x7fff001fecb3 = 0xe;
    *(uint8_t*)0x7fff001fecb2 = 0x9e;
    *(uint8_t*)0x7fff001fecb1 = 0x40;
    *(uint64_t*)0x7fff001fecb0 = v4118;

    // 0x140f35241: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0xbc;
    *(uint8_t*)0x7fff001fed45 = 0x3e;
    *(uint8_t*)0x7fff001fed44 = 0x60;
    *(uint8_t*)0x7fff001fed43 = 0xf0;
    *(uint8_t*)0x7fff001fed42 = 0x6f;
    *(uint8_t*)0x7fff001fed41 = 0x23;
    *(uint64_t*)0x7fff001fed40 = v4145;

    // 0x140f3524c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v4164;

    // 0x140f35277: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140f3528b: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3;
    *(uint64_t*)0x7fff001fedd0 = v4245;

    // 0x140f3529c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xdd;
    *(uint8_t*)0x7fff001fedfe = 0xc1;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xe8;
    *(uint8_t*)0x7fff001fedfb = 0x92;
    *(uint8_t*)0x7fff001fedfa = 0x8f;
    *(uint8_t*)0x7fff001fedf9 = 0xfd;
    *(uint64_t*)0x7fff001fedf8 = v4192;

    // 0x140f352dc: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4336;

    // 0x140f35331: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4444;

    // 0x140f35368: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fec60 = v4499;

    // 0x140f35373: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4426;

    // 0x140f3538c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4557;

    // 0x140f353d6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f353dc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4661;

    // 0x140f353ed: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4678;

    // 0x140f35408: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x140f354d8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t594;
    *(uint8_t*)0x7fff001fed76 = t595;
    *(uint8_t*)0x7fff001fed75 = t596;
    *(uint8_t*)0x7fff001fed74 = t597;
    *(uint8_t*)0x7fff001fed73 = t598;
    *(uint8_t*)0x7fff001fed72 = t599;
    *(uint8_t*)0x7fff001fed71 = t600;
    *(uint64_t*)0x7fff001fed70 = v4948;

    // 0x140f354e3: mov dword ptr [rbp - 0x14], r10d
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint32_t*)0x7fff001fee1c = t602;

    // 0x140f35525: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t603;
    *(uint8_t*)0x7fff001fecc6 = t604;
    *(uint8_t*)0x7fff001fecc5 = t605;
    *(uint8_t*)0x7fff001fecc4 = t606;
    *(uint8_t*)0x7fff001fecc3 = t607;
    *(uint8_t*)0x7fff001fecc2 = t608;
    *(uint8_t*)0x7fff001fecc1 = t609;
    *(uint64_t*)0x7fff001fecc0 = v5042;

    // 0x140f3552f: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = t610;

    // 0x140f35576: mov qword ptr [rcx + r9], rdi
    *(uint64_t*)0x7fff001fec60 = v5113;

    // 0x140f35585: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xef;
    *(uint64_t*)0x7fff001ff008 = v5130;

    // 0x140f355bc: mov eax, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x140f355bf: and eax, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140f355d1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t612;
    *(uint8_t*)0x7fff001fed7e = t613;
    *(uint8_t*)0x7fff001fed7d = t614;
    *(uint8_t*)0x7fff001fed7c = t615;
    *(uint8_t*)0x7fff001fed7b = t616;
    *(uint8_t*)0x7fff001fed7a = t617;
    *(uint8_t*)0x7fff001fed79 = t618;
    *(uint64_t*)0x7fff001fed78 = v5225;

    // 0x140f355ef: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t619;
    *(uint8_t*)0x7fff001fee2f = t619;

    // 0x140f35642: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t620;
    *(uint8_t*)0x7fff001fecce = t621;
    *(uint8_t*)0x7fff001feccd = t622;
    *(uint8_t*)0x7fff001feccc = t623;
    *(uint8_t*)0x7fff001feccb = t624;
    *(uint8_t*)0x7fff001fecca = t625;
    *(uint8_t*)0x7fff001fecc9 = t626;
    *(uint64_t*)0x7fff001fecc8 = v5338;

    // 0x140f3564d: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t627;
    *(uint8_t*)0x7fff001fee2e = t627;

    // 0x140f35680: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint8_t*)0x7fff001fec67 = 0x6e;
    *(uint8_t*)0x7fff001fec66 = 0xbc;
    *(uint8_t*)0x7fff001fec65 = 0x3e;
    *(uint8_t*)0x7fff001fec64 = 0x60;
    *(uint8_t*)0x7fff001fec63 = 0xf0;
    *(uint8_t*)0x7fff001fec62 = 0x6f;
    *(uint8_t*)0x7fff001fec61 = 0x23;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffff6ebc3e60f06f23de;

    // 0x140f3568f: mov ecx, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x140f356a2: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t629;
    *(uint8_t*)0x7fff001fecd6 = t630;
    *(uint8_t*)0x7fff001fecd5 = t631;
    *(uint8_t*)0x7fff001fecd4 = t632;
    *(uint8_t*)0x7fff001fecd3 = t633;
    *(uint8_t*)0x7fff001fecd2 = t634;
    *(uint8_t*)0x7fff001fecd1 = t635;
    *(uint64_t*)0x7fff001fecd0 = v5453;

    // 0x140f356b1: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t636;
    *(uint32_t*)0x7fff001fed64 = t637;

    // 0x140f356b7: movzx ecx, cl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x140f356ba: and ecx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x140f356bc: or ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x140f35711: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x6e;
    *(uint8_t*)0x7fff001fecf6 = 0xbc;
    *(uint8_t*)0x7fff001fecf5 = 0x3e;
    *(uint8_t*)0x7fff001fecf4 = 0x60;
    *(uint8_t*)0x7fff001fecf3 = 0xf0;
    *(uint8_t*)0x7fff001fecf2 = 0x6f;
    *(uint8_t*)0x7fff001fecf1 = 0x23;
    *(uint64_t*)0x7fff001fecf0 = v5594;

    // 0x140f35730: cmp rcx, 0x14
    *(bytes<0>*)<sym> = 0xf06f23de;

    // 0x140f3574c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x6e;
    *(uint8_t*)0x7fff001fecfe = 0xbc;
    *(uint8_t*)0x7fff001fecfd = 0x3e;
    *(uint8_t*)0x7fff001fecfc = 0x60;
    *(uint8_t*)0x7fff001fecfb = 0xf0;
    *(uint8_t*)0x7fff001fecfa = 0x6f;
    *(uint8_t*)0x7fff001fecf9 = 0x23;
    *(uint64_t*)0x7fff001fecf8 = v5672;

    // 0x140f3584a: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x91;
    *(uint8_t*)0x7fff001fed06 = 0x44;
    *(uint8_t*)0x7fff001fed05 = 0x41;
    *(uint8_t*)0x7fff001fed04 = 0x9e;
    *(uint8_t*)0x7fff001fed03 = 0xf;
    *(uint8_t*)0x7fff001fed02 = 0xb0;
    *(uint8_t*)0x7fff001fed01 = 0xc8;
    *(uint64_t*)0x7fff001fed00 = v5960;

    // 0x140f35896: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x824047caa04d15da;

    // 0x140f358c5: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6108;

    // 0x140f358d4: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0x46;
    *(uint8_t*)0x7fff001fecdc = 0xa0;
    *(uint8_t*)0x7fff001fecdb = 0x94;
    *(uint8_t*)0x7fff001fecda = 0x63;
    *(uint8_t*)0x7fff001fecd9 = 0x9e;
    *(uint64_t*)0x7fff001fecd8 = v6137;

    // 0x140f35a04: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6479;

    // 0x140f35a16: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t642;
    *(uint8_t*)0x7fff001fee2b = t642;

    // 0x140f35a49: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t643;
    *(uint8_t*)0x7fff001fece6 = t644;
    *(uint8_t*)0x7fff001fece5 = t645;
    *(uint8_t*)0x7fff001fece4 = t646;
    *(uint8_t*)0x7fff001fece3 = t647;
    *(uint8_t*)0x7fff001fece2 = t648;
    *(uint8_t*)0x7fff001fece1 = t649;
    *(uint64_t*)0x7fff001fece0 = v6567;

    // 0x140f35a69: and r9d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x140f35a6c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t651;
    *(uint8_t*)0x7fff001fedde = t652;
    *(uint8_t*)0x7fff001feddd = t653;
    *(uint8_t*)0x7fff001feddc = t654;
    *(uint8_t*)0x7fff001feddb = t655;
    *(uint8_t*)0x7fff001fedda = t656;
    *(uint8_t*)0x7fff001fedd9 = t657;
    *(uint64_t*)0x7fff001fedd8 = v6616;

    // 0x140f35a70: and r11d, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x140f35a73: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t659;
    *(uint8_t*)0x7fff001fede6 = t660;
    *(uint8_t*)0x7fff001fede5 = t661;
    *(uint8_t*)0x7fff001fede4 = t662;
    *(uint8_t*)0x7fff001fede3 = t663;
    *(uint8_t*)0x7fff001fede2 = t664;
    *(uint8_t*)0x7fff001fede1 = t665;
    *(uint64_t*)0x7fff001fede0 = v6635;

    // 0x140f35b0d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6806;

    // 0x140f35b22: cmp r11, rcx
    *(bytes<0>*)<sym> = t666;

    // 0x140f35b62: cmp r15, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x140f35b69: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t668;
    *(uint8_t*)0x7fff001fee2c = t668;

    // 0x140f35ba6: cmp r15, rcx
    *(bytes<0>*)<sym> = t669;

    // 0x140f35bad: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t670;
    *(uint8_t*)0x7fff001fee2d = t670;

    // 0x140f35c1d: movzx r14d, r13b
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x140f35c21: and r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t673;

    // 0x140f35c2c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t674;
    *(uint8_t*)0x7fff001fecee = t675;
    *(uint8_t*)0x7fff001feced = t676;
    *(uint8_t*)0x7fff001fecec = t677;
    *(uint8_t*)0x7fff001feceb = t678;
    *(uint8_t*)0x7fff001fecea = t679;
    *(uint8_t*)0x7fff001fece9 = t680;
    *(uint64_t*)0x7fff001fece8 = v7170;

    // 0x140f35c3e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7191;

    // 0x140f35c6a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t681;
    *(uint8_t*)0x7fff001fed8e = t682;
    *(uint8_t*)0x7fff001fed8d = t683;
    *(uint8_t*)0x7fff001fed8c = t684;
    *(uint8_t*)0x7fff001fed8b = t685;
    *(uint8_t*)0x7fff001fed8a = t686;
    *(uint8_t*)0x7fff001fed89 = t687;
    *(uint64_t*)0x7fff001fed88 = v7237;

    // 0x140f35c90: mov esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t610;

    // 0x140f35c9a: mov r8d, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t637;

    // 0x140f35ca9: mov ecx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140f35cb1: mov ebx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140f35cb3: mov edi, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x140f35cc4: cmp bl, r8b
    *(bytes<0>*)<sym> = t690;

    // 0x140f35cce: cmp r8b, dil
    *(bytes<0>*)<sym> = t691;

    // 0x140f35cd1: mov r8d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x140f35cd8: lea ebx, [r8*8]
    *(bytes<0>*)<sym> = t693;

    // 0x140f35ce3: cmp r8b, cl
    *(bytes<0>*)<sym> = t694;

    // 0x140f35cf7: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0xf0;
    *(uint8_t*)0x7fff001fee1e = 0x6f;
    *(uint8_t*)0x7fff001fee1d = 0x23;
    *(uint8_t*)0x7fff001fee1c = 0xde;
    *(uint32_t*)0x7fff001fee1c = 0xf06f23de;

    // 0x140f35d05: movzx ecx, bl
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x140f35d61: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t697;
    *(uint8_t*)0x7fff001fedbe = t698;
    *(uint8_t*)0x7fff001fedbd = t699;
    *(uint8_t*)0x7fff001fedbc = t700;
    *(uint8_t*)0x7fff001fedbb = t701;
    *(uint8_t*)0x7fff001fedba = t702;
    *(uint8_t*)0x7fff001fedb9 = t703;
    *(uint64_t*)0x7fff001fedb8 = v7559;

    // 0x140f35dc2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t704;
    *(uint8_t*)0x7fff001fee06 = t705;
    *(uint8_t*)0x7fff001fee05 = t706;
    *(uint8_t*)0x7fff001fee04 = t707;
    *(uint8_t*)0x7fff001fee03 = t708;
    *(uint8_t*)0x7fff001fee02 = t709;
    *(uint8_t*)0x7fff001fee01 = t710;
    *(uint64_t*)0x7fff001fee00 = v7682;

    // 0x140f35e04: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7740;

    // 0x140f35e11: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t711;
    *(uint8_t*)0x7fff001fed0e = t712;
    *(uint8_t*)0x7fff001fed0d = t713;
    *(uint8_t*)0x7fff001fed0c = t714;
    *(uint8_t*)0x7fff001fed0b = t715;
    *(uint8_t*)0x7fff001fed0a = t716;
    *(uint8_t*)0x7fff001fed09 = t717;
    *(uint64_t*)0x7fff001fed08 = v7667;

    // 0x140f35e1b: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t718;
    *(uint8_t*)0x7fff001fee26 = t719;
    *(uint8_t*)0x7fff001fee25 = t720;
    *(uint8_t*)0x7fff001fee24 = t721;
    *(uint8_t*)0x7fff001fee23 = t722;
    *(uint8_t*)0x7fff001fee22 = t723;
    *(uint8_t*)0x7fff001fee21 = t724;
    *(uint64_t*)0x7fff001fee20 = v7783;

    // 0x140f35e29: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t725;
    *(uint8_t*)0x7fff001fedce = t726;
    *(uint8_t*)0x7fff001fedcd = t727;
    *(uint8_t*)0x7fff001fedcc = t728;
    *(uint8_t*)0x7fff001fedcb = t729;
    *(uint8_t*)0x7fff001fedca = t730;
    *(uint8_t*)0x7fff001fedc9 = t731;
    *(uint64_t*)0x7fff001fedc8 = v7807;

    // 0x140f35e3e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t732;
    *(uint8_t*)0x7fff001feda6 = t733;
    *(uint8_t*)0x7fff001feda5 = t734;
    *(uint8_t*)0x7fff001feda4 = t735;
    *(uint8_t*)0x7fff001feda3 = t736;
    *(uint8_t*)0x7fff001feda2 = t737;
    *(uint8_t*)0x7fff001feda1 = t738;
    *(uint64_t*)0x7fff001feda0 = v7840;

    // 0x140f35ed4: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t739;
    *(uint8_t*)0x7fff001fed6e = t740;
    *(uint8_t*)0x7fff001fed6d = t741;
    *(uint8_t*)0x7fff001fed6c = t742;
    *(uint8_t*)0x7fff001fed6b = t743;
    *(uint8_t*)0x7fff001fed6a = t744;
    *(uint8_t*)0x7fff001fed69 = t745;
    *(uint64_t*)0x7fff001fed68 = v7999;

    // 0x140f35f21: cmp rdx, rsi
    *(bytes<0>*)<sym> = t746;

    // 0x140f35f24: adc r8d, -1
    *(bytes<0>*)<sym> = t747;

    // 0x140f35f64: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t748;
    *(uint8_t*)0x7fff001fed96 = t749;
    *(uint8_t*)0x7fff001fed95 = t750;
    *(uint8_t*)0x7fff001fed94 = t751;
    *(uint8_t*)0x7fff001fed93 = t752;
    *(uint8_t*)0x7fff001fed92 = t753;
    *(uint8_t*)0x7fff001fed91 = t754;
    *(uint64_t*)0x7fff001fed90 = v7801;

    // 0x140f35f75: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t755;
    *(uint8_t*)0x7fff001fedc6 = t756;
    *(uint8_t*)0x7fff001fedc5 = t757;
    *(uint8_t*)0x7fff001fedc4 = t758;
    *(uint8_t*)0x7fff001fedc3 = t759;
    *(uint8_t*)0x7fff001fedc2 = t760;
    *(uint8_t*)0x7fff001fedc1 = t761;
    *(uint64_t*)0x7fff001fedc0 = v8169;

    // 0x140f35fae: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x1c22;

    // 0x140f35fb8: cmp di, si
    *(bytes<0>*)<sym> = 0xe3de;

    // 0x140f35fd8: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x3e43;

    // 0x140f35fea: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0xc1bd;

    // 0x140f35ff1: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x3e43;

    // 0x140f36155: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t762;
    *(uint8_t*)0x7fff001fed9e = t763;
    *(uint8_t*)0x7fff001fed9d = t764;
    *(uint8_t*)0x7fff001fed9c = t765;
    *(uint8_t*)0x7fff001fed9b = t766;
    *(uint8_t*)0x7fff001fed9a = t767;
    *(uint8_t*)0x7fff001fed99 = t768;
    *(uint64_t*)0x7fff001fed98 = v8838;

    // 0x140f36196: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t769;
    *(uint8_t*)0x7fff001fee26 = t770;
    *(uint8_t*)0x7fff001fee25 = t771;
    *(uint8_t*)0x7fff001fee24 = t772;
    *(uint8_t*)0x7fff001fee23 = t773;
    *(uint8_t*)0x7fff001fee22 = t774;
    *(uint8_t*)0x7fff001fee21 = t775;
    *(uint64_t*)0x7fff001fee20 = v8900;

    // 0x140f361dd: mov ebx, eax
    *(bytes<0>*)<sym> = t776;

    // 0x140f361df: and ebx, 0xfffff
    *(bytes<0>*)<sym> = t777;

    // 0x140f36222: shl ecx, 0x13
    *(bytes<0>*)<sym> = t778;

    // 0x140f36229: and eax, 0x7ffff
    *(bytes<0>*)<sym> = t779;

    // 0x140f3622e: or eax, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x140f36252: cmp r13, rbx
    *(bytes<0>*)<sym> = t781;

    // 0x140f36255: adc eax, 0
    *(bytes<0>*)<sym> = t782;

    // 0x140f36258: mov ebx, edi
    *(bytes<0>*)<sym> = t783;

    // 0x140f3625a: and ebx, eax
    *(bytes<0>*)<sym> = t784;

    // 0x140f3625c: cmp r9, rdx
    *(bytes<0>*)<sym> = t785;

    // 0x140f3625f: adc eax, edi
    *(bytes<0>*)<sym> = t786;

    // 0x140f36264: cmp r9, r8
    *(bytes<0>*)<sym> = t787;

    // 0x140f36267: sbb eax, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x140f36339: movzx eax, al
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x140f36340: or esi, eax
    *(bytes<0>*)<sym> = t791;

    // 0x140f36342: and esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t792;

    // 0x140f36389: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t793;
    *(uint8_t*)0x7fff001fee46 = t794;
    *(uint8_t*)0x7fff001fee45 = t795;
    *(uint8_t*)0x7fff001fee44 = t796;
    *(uint8_t*)0x7fff001fee43 = t797;
    *(uint8_t*)0x7fff001fee42 = t798;
    *(uint8_t*)0x7fff001fee41 = t799;
    *(uint64_t*)0x7fff001fee40 = v9508;

    // 0x140f36390: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t800;
    *(uint8_t*)0x7fff001fee4e = t801;
    *(uint8_t*)0x7fff001fee4d = t802;
    *(uint8_t*)0x7fff001fee4c = t803;
    *(uint8_t*)0x7fff001fee4b = t804;
    *(uint8_t*)0x7fff001fee4a = t805;
    *(uint8_t*)0x7fff001fee49 = t806;
    *(uint64_t*)0x7fff001fee48 = v9521;

    // 0x140f3639b: mov qword ptr [r9 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t807;
    *(uint8_t*)0x7fff001fee76 = t808;
    *(uint8_t*)0x7fff001fee75 = t809;
    *(uint8_t*)0x7fff001fee74 = t810;
    *(uint8_t*)0x7fff001fee73 = t811;
    *(uint8_t*)0x7fff001fee72 = t812;
    *(uint8_t*)0x7fff001fee71 = t813;
    *(uint64_t*)0x7fff001fee70 = v9534;

    // 0x140f363a3: mov qword ptr [r9 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t814;
    *(uint8_t*)0x7fff001fee8e = t815;
    *(uint8_t*)0x7fff001fee8d = t816;
    *(uint8_t*)0x7fff001fee8c = t817;
    *(uint8_t*)0x7fff001fee8b = t818;
    *(uint8_t*)0x7fff001fee8a = t819;
    *(uint8_t*)0x7fff001fee89 = t820;
    *(uint64_t*)0x7fff001fee88 = v9547;

    // 0x140f363ab: mov qword ptr [r9 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t821;
    *(uint8_t*)0x7fff001fee96 = t822;
    *(uint8_t*)0x7fff001fee95 = t823;
    *(uint8_t*)0x7fff001fee94 = t824;
    *(uint8_t*)0x7fff001fee93 = t825;
    *(uint8_t*)0x7fff001fee92 = t826;
    *(uint8_t*)0x7fff001fee91 = t827;
    *(uint64_t*)0x7fff001fee90 = v9560;

    // 0x140f363b6: mov qword ptr [r9 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t828;
    *(uint8_t*)0x7fff001feece = t829;
    *(uint8_t*)0x7fff001feecd = t830;
    *(uint8_t*)0x7fff001feecc = t831;
    *(uint8_t*)0x7fff001feecb = t832;
    *(uint8_t*)0x7fff001feeca = t833;
    *(uint8_t*)0x7fff001feec9 = t834;
    *(uint64_t*)0x7fff001feec8 = v9573;

    // 0x140f363bd: mov qword ptr [r9 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t835;
    *(uint8_t*)0x7fff001feeee = t836;
    *(uint8_t*)0x7fff001feeed = t837;
    *(uint8_t*)0x7fff001feeec = t838;
    *(uint8_t*)0x7fff001feeeb = t839;
    *(uint8_t*)0x7fff001feeea = t840;
    *(uint8_t*)0x7fff001feee9 = t841;
    *(uint64_t*)0x7fff001feee8 = v7989;

    // 0x140f363c8: mov qword ptr [r9 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t842;
    *(uint8_t*)0x7fff001fef36 = t843;
    *(uint8_t*)0x7fff001fef35 = t844;
    *(uint8_t*)0x7fff001fef34 = t845;
    *(uint8_t*)0x7fff001fef33 = t846;
    *(uint8_t*)0x7fff001fef32 = t847;
    *(uint8_t*)0x7fff001fef31 = t848;
    *(uint64_t*)0x7fff001fef30 = v9597;

    // 0x140f363d6: mov qword ptr [r9 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t849;
    *(uint8_t*)0x7fff001fef3e = t850;
    *(uint8_t*)0x7fff001fef3d = t851;
    *(uint8_t*)0x7fff001fef3c = t852;
    *(uint8_t*)0x7fff001fef3b = t853;
    *(uint8_t*)0x7fff001fef3a = t854;
    *(uint8_t*)0x7fff001fef39 = t855;
    *(uint64_t*)0x7fff001fef38 = v9610;

    // 0x140f363e1: mov qword ptr [r9 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t856;
    *(uint8_t*)0x7fff001fef46 = t857;
    *(uint8_t*)0x7fff001fef45 = t858;
    *(uint8_t*)0x7fff001fef44 = t859;
    *(uint8_t*)0x7fff001fef43 = t860;
    *(uint8_t*)0x7fff001fef42 = t861;
    *(uint8_t*)0x7fff001fef41 = t862;
    *(uint64_t*)0x7fff001fef40 = v9623;

    // 0x140f363e8: mov qword ptr [r9 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t863;
    *(uint8_t*)0x7fff001fef66 = t864;
    *(uint8_t*)0x7fff001fef65 = t865;
    *(uint8_t*)0x7fff001fef64 = t866;
    *(uint8_t*)0x7fff001fef63 = t867;
    *(uint8_t*)0x7fff001fef62 = t868;
    *(uint8_t*)0x7fff001fef61 = t869;
    *(uint64_t*)0x7fff001fef60 = v9323;

    // 0x140f363ef: mov qword ptr [r9 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t870;
    *(uint8_t*)0x7fff001fef96 = t871;
    *(uint8_t*)0x7fff001fef95 = t872;
    *(uint8_t*)0x7fff001fef94 = t873;
    *(uint8_t*)0x7fff001fef93 = t874;
    *(uint8_t*)0x7fff001fef92 = t875;
    *(uint8_t*)0x7fff001fef91 = t876;
    *(uint64_t*)0x7fff001fef90 = v9368;

    // 0x140f363fc: and edx, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x140f36400: movzx eax, al
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t878;

    // 0x140f36403: and eax, edx
    *(bytes<0>*)<sym> = t879;

    // 0x140f36405: or eax, esi
    *(bytes<0>*)<sym> = t880;

    // 0x140f3641f: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t881;
    *(uint8_t*)0x7fff001fefae = t882;
    *(uint8_t*)0x7fff001fefad = t883;
    *(uint8_t*)0x7fff001fefac = t884;
    *(uint8_t*)0x7fff001fefab = t885;
    *(uint8_t*)0x7fff001fefaa = t886;
    *(uint8_t*)0x7fff001fefa9 = t887;
    *(uint64_t*)0x7fff001fefa8 = v9721;

    // 0x140f36426: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t888;
    *(uint8_t*)0x7fff001fefa6 = t889;
    *(uint8_t*)0x7fff001fefa5 = t890;
    *(uint8_t*)0x7fff001fefa4 = t891;
    *(uint8_t*)0x7fff001fefa3 = t892;
    *(uint8_t*)0x7fff001fefa2 = t893;
    *(uint8_t*)0x7fff001fefa1 = t894;
    *(uint64_t*)0x7fff001fefa0 = v9713;

    // 0x140f3649e: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t895;
    *(uint8_t*)0x7fff001fefb6 = t896;
    *(uint8_t*)0x7fff001fefb5 = t897;
    *(uint8_t*)0x7fff001fefb4 = t898;
    *(uint8_t*)0x7fff001fefb3 = t899;
    *(uint8_t*)0x7fff001fefb2 = t900;
    *(uint8_t*)0x7fff001fefb1 = t901;
    *(uint64_t*)0x7fff001fefb0 = v9856;

    // 0x140f36521: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t902;
    *(uint8_t*)0x7fff001fefde = t903;
    *(uint8_t*)0x7fff001fefdd = t904;
    *(uint8_t*)0x7fff001fefdc = t905;
    *(uint8_t*)0x7fff001fefdb = t906;
    *(uint8_t*)0x7fff001fefda = t907;
    *(uint8_t*)0x7fff001fefd9 = t908;
    *(uint64_t*)0x7fff001fefd8 = v9981;

    // 0x14038fef3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14038fef8;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t909;

    // 0x14038ff00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14038ff04;

    // 0x1401def68: push rsi
    *(uint8_t*)0x7fff001feff7 = t910;
    *(uint8_t*)0x7fff001feff6 = t911;
    *(uint8_t*)0x7fff001feff5 = t912;
    *(uint8_t*)0x7fff001feff4 = t913;
    *(uint8_t*)0x7fff001feff3 = t914;
    *(uint8_t*)0x7fff001feff2 = t915;
    *(uint8_t*)0x7fff001feff1 = t916;
    *(uint64_t*)0x7fff001feff0 = v10250;

    // 0x1401def69: push rbx
    *(uint8_t*)0x7fff001fefef = t917;
    *(uint8_t*)0x7fff001fefee = t918;
    *(uint8_t*)0x7fff001fefed = t919;
    *(uint8_t*)0x7fff001fefec = t920;
    *(uint8_t*)0x7fff001fefeb = t921;
    *(uint8_t*)0x7fff001fefea = t922;
    *(uint8_t*)0x7fff001fefe9 = t923;
    *(uint64_t*)0x7fff001fefe8 = v10280;

    // 0x1401defe7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1d;
    *(uint8_t*)0x7fff001fefb9 = 0xef;
    *(uint64_t*)0x7fff001fefb8 = 0x1401defe9;

    // 0x69db039ee1d6dc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x69db039ee1d6dca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x69db039ee1d6dcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x69db039ee1d6dce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x69db039ee1d6dd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x69db039ee1d6dd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x69db039ee1d6dd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x69db039ee1d6dd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x69db039ee1d6dd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x69db039ee1d6dda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x69db039ee1d6ddc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x69db039ee1d6dde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x69db039ee1d6de0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x69db039ee1d6de2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x69db039ee1d6de4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x69db039ee1d6de6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x69db039ee1d6de8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x69db039ee1d6dea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x69db039ee1d6dec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x69db039ee1d6dee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x69db039ee1d6df0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x69db039ee1d6df2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x69db039ee1d6df4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x69db039ee1d6df6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x69db039ee1d6df8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x69db039ee1d6dfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x69db039ee1d6dfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x69db039ee1d6dfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x69db039ee1d6e00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x69db039ee1d6e02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x69db039ee1d6e04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x69db039ee1d6e06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x69db039ee1d6e08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x69db039ee1d6e0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x69db039ee1d6e0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x69db039ee1d6e0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x69db039ee1d6e10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x69db039ee1d6e12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x69db039ee1d6e14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x69db039ee1d6e16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x69db039ee1d6e18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;
```
