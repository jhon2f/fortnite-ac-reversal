# Devirtualized pseudocode — chain bdll_18039d240

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039d240` |
| seed | `0x366131bfcb4ebcd2` |
| insns_emulated | `3770` |
| expected_insns | `1328` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaa2a3fd8e7807f98` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1307 |
| raw mem_writes | 6042 |
| stmts after lifting | 2791 |
| constant-only writes before fold | 1170 |
| constant-only writes after fold  | 1170 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 640 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x4eaf9338be00094c
   rcx = 0x0
   rdx = 0x0
   r12 = 0xe68d7038e01071
   r13 = 0xfc61f7
   rsp = 0x7fff001fef98
   rip = 0xaa2a3fd8e7807f9a
```

## CSE common sub-expressions

```
    t1 = (v3362 & v3360)
    t2 = (v3382 >> 0x25)
    t3 = (v3347 + v3391)
    t4 = (v3393 & v3360)
    t5 = zext<?>(v3410)
    t6 = zext<?>(v3413)
    t7 = (v3414 << 0x25)
    t8 = (v3604 | v3395)
    t9 = (v3618 - v3611)
   t10 = (v3634 - v3611)
   t11 = (v3611 + v3630)
   t12 = (v3638 - v3630)
   t13 = (0x120 + v4099)
   t14 = (v4101 & v3777)
   t15 = zext<?>(v4120)
   t16 = zext<?>(v4123)
   t17 = (v4124 << 0x25)
   t18 = (v4132 | v4105)
   t19 = (v4099 + v4146)
   t20 = (v4148 & v4103)
   t21 = zext<?>(v4165)
   t22 = (v4166 << 0x25)
   t23 = (v4174 | v4150)
   t24 = (v3919 - v4181)
   t25 = (v4277 - v4239)
   t26 = (v4279 - v4273)
   t27 = (v4237 - v4139)
   t28 = (v4324 * v3500)
   t29 = (v4335 >> 0x29)
   t30 = (v4346 * v3347)
   t31 = (v4352 >> 0x29)
   t32 = -(v4361)
   t33 = (v4365 & v4373)
   t34 = (v4382 - v4363)
   t35 = zext<?>(v4424)
   t36 = zext<?>(v4433)
   t37 = (v4397 & v4373)
   t38 = zext<?>(v4457)
   t39 = zext<?>(v4479)
   t40 = zext<?>(v4487)
   t41 = (v4384 >> 0x3f)
   t42 = (v4502 >> 0x3f)
   t43 = zext<?>(v4511)
   t44 = zext<?>(v4519)
   t45 = concat(extract<63:8>(v4520), (extract<7:0>(v4495) ^ extract<7:0>(v4487)))
   t46 = concat(extract<63:8>(v4520), ((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)))
   t47 = concat(extract<63:8>(v4520), (((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487)))
   t48 = (v4458 << 0x29)
   t49 = (v4543 | v4442)
   t50 = (v4559 ^ v4557)
   t51 = (v4561 * v4557)
   t52 = (v4572 >> 0x3c)
   t53 = (v4581 >> 0x20)
   t54 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t55 = (v4590 ^ v4568)
   t56 = (v4617 ^ v4604)
   t57 = (v4619 * v4604)
   t58 = (v4630 >> 0x3c)
   t59 = (v4639 >> 0x20)
   t60 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
   t61 = (v4597 * v4557)
   t62 = (v4648 ^ v4626)
   t63 = (v4659 * v4604)
   t64 = (v4655 ^ v4666)
   t65 = (v4679 ^ v4677)
   t66 = (v4681 * v4677)
   t67 = (v4692 >> 0x3c)
   t68 = (v4701 >> 0x20)
   t69 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t70 = (v4717 ^ v4670)
   t71 = (v4710 ^ v4688)
   t72 = (v4726 * v4677)
   t73 = (v4733 ^ v4666)
   t74 = (v4744 ^ v4737)
   t75 = (v4746 | v4719)
   t76 = (v4550 ^ v4760)
   t77 = (v4762 * v4760)
   t78 = (v4773 >> 0x3c)
   t79 = (v4782 >> 0x20)
   t80 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t81 = (v4791 ^ v4769)
   t82 = (v4798 * v4760)
   t83 = (v4805 ^ v4666)
   t84 = (v4816 ^ v4809)
   t85 = (v4818 | v4753)
   t86 = (v4273 + v4832)
   t87 = concat(extract<63:8>(v4520), ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487))))
   t88 = concat(extract<63:8>(v4825), ((v4830 == 0) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v4825), (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487)))))
   t90 = concat(extract<63:8>(v4495), (extract<7:0>(v4495) ^ (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487))))))
   t91 = concat(extract<63:8>(v4495), ((extract<7:0>(v4495) ^ (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487))))) & extract<7:0>(v4511)))
   t92 = (v4865 - v4139)
   t93 = (v4867 + v4190)
   t94 = (v4883 + v4139)
   t95 = (v4875 - v4883)
   t96 = (v4895 + v4887)
   t97 = concat(extract<63:8>(v4495), (((extract<7:0>(v4495) ^ (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487))))) & extract<7:0>(v4511)) ^ (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487))))))
   t98 = zext<?>(v4913)
   t99 = (v4916 * v4914)
  t100 = (v4897 + v4918)
  t101 = (v4938 >> 0x25)
  t102 = (v4947 >> 0x25)
  t103 = -(v4956)
  t104 = (v4958 & v4966)
  t105 = (v4975 & v4966)
  t106 = zext<?>(v5009)
  t107 = zext<?>(v5026)
  t108 = zext<?>(v5035)
  t109 = zext<?>(v5073)
  t110 = (v5071 << 0x25)
  t111 = zext<?>(v5098)
  t112 = zext<?>(v5106)
  t113 = zext<?>(v5114)
  t114 = zext<?>(v5122)
  t115 = concat(extract<63:8>(v5130), (extract<7:0>(v5122) ^ extract<7:0>(v5106)))
  t116 = (v5141 ^ v5139)
  t117 = (v5145 * v5139)
  t118 = (v5156 >> 0x3c)
  t119 = (v5165 >> 0x20)
  t120 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
  t121 = concat(extract<63:8>(v5130), ((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)))
  t122 = concat(extract<63:8>(v5130), (((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106)))
  t123 = (v5174 ^ v5152)
  t124 = (v5195 * v5139)
  t125 = (v5208 ^ v5206)
  t126 = (v5210 * v5206)
  t127 = (v5221 >> 0x3c)
  t128 = (v5230 >> 0x20)
  t129 = (v5232 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
  t130 = (v5239 ^ v5217)
  t131 = (v5246 * v5206)
  t132 = (v5202 ^ v5253)
  t133 = (v5266 ^ v5264)
  t134 = (v5281 * v5264)
  t135 = (v5292 >> 0x3c)
  t136 = (v5301 >> 0x20)
  t137 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
  t138 = (v5317 ^ v5257)
  t139 = (v5310 ^ v5288)
  t140 = (v5326 * v5264)
  t141 = (v5333 ^ v5253)
  t142 = (v5344 ^ v5337)
  t143 = (v5346 | v5319)
  t144 = (v5362 ^ v5360)
  t145 = (v5364 * v5360)
  t146 = (v5375 >> 0x3c)
  t147 = (v5384 >> 0x20)
  t148 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t149 = (v5393 ^ v5371)
  t150 = (v5400 * v5360)
  t151 = (v5407 ^ v5253)
  t152 = (v5418 ^ v5411)
  t153 = (v5420 | v5353)
  t154 = concat(extract<63:8>(v5130), ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106))))
  t155 = concat(extract<63:8>(v5427), ((v5432 == 0) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v5427), (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106)))))
  t157 = concat(extract<63:8>(v5445), (extract<7:0>(v5122) ^ (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106))))))
  t158 = concat(extract<63:8>(v5445), ((extract<7:0>(v5122) ^ (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106))))) & extract<7:0>(v5122)))
  t159 = (v5461 & v5463)
  t160 = (v4936 + v5472)
  t161 = (v5474 & v5463)
  t162 = concat(extract<63:8>(v5445), (((extract<7:0>(v5122) ^ (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106))))) & extract<7:0>(v5122)) ^ (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106))))))
  t163 = zext<?>(v5491)
  t164 = (v5494 | v4054)
  t165 = (v5527 * v5509)
  t166 = (v5533 >> 0x29)
  t167 = (v5542 >> 0x29)
  t168 = zext<?>(v5559)
  t169 = (v5560 << 0x29)
  t170 = (v5568 | v5476)
  t171 = (v5584 - v5575)
  t172 = (v5598 + v5575)
  t173 = (v5586 * v4922)
  t174 = (v5606 + v5627)
  t175 = (v5631 - v5529)
  t176 = (v5639 + v4007)
  t177 = (v5723 >> 0xa)
  t178 = (v5745 ^ v5743)
  t179 = (v5747 * v5743)
  t180 = (v5758 >> 0x3c)
  t181 = (v5767 >> 0x20)
  t182 = (v5769 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
  t183 = (v5688 * v5614)
  t184 = (v5783 + v5698)
  t185 = (v5776 ^ v5754)
  t186 = (v5795 * v5743)
  t187 = (v5808 ^ v5806)
  t188 = (v5810 * v5806)
  t189 = (v5821 >> 0x3c)
  t190 = (v5830 >> 0x20)
  t191 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t192 = (v5839 ^ v5817)
  t193 = (v5846 * v5806)
  t194 = (v5802 ^ v5853)
  t195 = (v5866 ^ v5864)
  t196 = (v5868 * v5864)
  t197 = (v5879 >> 0x3c)
  t198 = (v5888 >> 0x20)
  t199 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t200 = (v5904 + v5857)
  t201 = (v5897 ^ v5875)
  t202 = (v5914 * v5864)
  t203 = (v5921 ^ v5853)
  t204 = (v5934 ^ v5932)
  t205 = (v5947 * v5932)
  t206 = (v5958 >> 0x3c)
  t207 = (v5967 >> 0x20)
  t208 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
  t209 = (v5983 ^ v5925)
  t210 = (v5976 ^ v5954)
  t211 = (v5992 * v5932)
  t212 = (v5999 ^ v5853)
  t213 = (v6010 ^ v6003)
  t214 = (v6012 | v5985)
  t215 = concat(0x0, ((v6041 == 1) ? 0x1 : 0x0))
  t216 = (v6047 ^ v6045)
  t217 = (v6049 * v6045)
  t218 = (v6060 >> 0x3c)
  t219 = (v6069 >> 0x20)
  t220 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
  t221 = (v6078 ^ v6056)
  t222 = (v6085 * v6045)
  t223 = (v6092 ^ v5853)
  t224 = concat(0x0, ((v6118 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6164)
  t226 = (v5906 * v6165)
  t227 = (v6216 - v6201)
  t228 = (v6218 * v5496)
  t229 = (v6201 + v6226)
  t230 = (v6194 - v6241)
  t231 = (v6251 + v6243)
  t232 = (v6265 ^ v6261)
  t233 = (v6267 * v6261)
  t234 = (v6278 >> 0x3c)
  t235 = (v6287 >> 0x20)
  t236 = (v6289 >> (zext<64>(extract<7:0>(v6280)) & 0x3f))
  t237 = (v6305 ^ v6303)
  t238 = (v6309 * v6303)
  t239 = (v6320 >> 0x3c)
  t240 = (v6329 >> 0x20)
  t241 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
  t242 = (v6296 ^ v6274)
  t243 = (v6345 * v6261)
  t244 = (v6338 ^ v6316)
  t245 = (v6356 * v6303)
  t246 = (v6241 + v6367)
  t247 = (v6410 - v6402)
  t248 = (v6352 ^ v6363)
  t249 = concat(0x0, ((v6446 == 1) ? 0x1 : 0x0))
  t250 = (v6452 ^ v6450)
  t251 = (v6454 * v6450)
  t252 = (v6465 >> 0x3c)
  t253 = (v6474 >> 0x20)
  t254 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t255 = (v6483 ^ v6461)
  t256 = (v6490 * v6450)
  t257 = (v6497 ^ v6363)
  t258 = concat(0x0, ((v6530 == 1) ? 0x1 : 0x0))
  t259 = (v6536 ^ v6534)
  t260 = (v6549 * v6534)
  t261 = (v6560 >> 0x3c)
  t262 = (v6569 >> 0x20)
  t263 = (v6571 >> (zext<64>(extract<7:0>(v6562)) & 0x3f))
  t264 = (v6578 ^ v6556)
  t265 = (v6585 * v6534)
  t266 = (v6592 ^ v6363)
  t267 = concat(0x0, ((v6611 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v6617)
  t269 = (v6647 ^ v6645)
  t270 = (v6649 * v6645)
  t271 = (v6660 >> 0x3c)
  t272 = (v6669 >> 0x20)
  t273 = (v6671 >> (zext<64>(extract<7:0>(v6662)) & 0x3f))
  t274 = (v6678 ^ v6656)
  t275 = (v6685 * v6645)
  t276 = (v6692 ^ v6363)
  t277 = (v6714 - v6402)
  t278 = (v6732 + v6724)
  t279 = (v6767 - v6759)
  t280 = (v6781 ^ v6777)
  t281 = (v6783 * v6777)
  t282 = (v6794 >> 0x3c)
  t283 = (v6803 >> 0x20)
  t284 = (v6805 >> (zext<64>(extract<7:0>(v6796)) & 0x3f))
  t285 = (v6821 ^ v6819)
  t286 = (v6823 * v6819)
  t287 = (v6834 >> 0x3c)
  t288 = (v6843 >> 0x20)
  t289 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
  t290 = (v6812 ^ v6790)
  t291 = (v6859 * v6777)
  t292 = (v6852 ^ v6830)
  t293 = (v6870 * v6819)
  t294 = concat(extract<63:8>(v6881), 0x0)
  t295 = (v6866 ^ v6877)
  t296 = concat(0x0, ((v6931 == 1) ? 0x1 : 0x0))
  t297 = (v6937 ^ v6935)
  t298 = (v6939 * v6935)
  t299 = (v6950 >> 0x3c)
  t300 = (v6959 >> 0x20)
  t301 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
  t302 = (v6968 ^ v6946)
  t303 = (v6997 * v6935)
  t304 = (v7004 ^ v6877)
  t305 = concat(0x0, ((v7030 == 1) ? 0x1 : 0x0))
  t306 = (v7034 ^ v7036)
  t307 = (v7038 * v7036)
  t308 = (v7049 >> 0x3c)
  t309 = (v7058 >> 0x20)
  t310 = (v7060 >> (zext<64>(extract<7:0>(v7051)) & 0x3f))
  t311 = (v7067 ^ v7045)
  t312 = (v7074 * v7036)
  t313 = (v7081 ^ v6877)
  t314 = concat(0x0, ((v7100 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v7106)
  t316 = (v6779 ^ v7123)
  t317 = (v7125 * v7123)
  t318 = (v7136 >> 0x3c)
  t319 = (v7145 >> 0x20)
  t320 = (v7147 >> (zext<64>(extract<7:0>(v7138)) & 0x3f))
  t321 = (v7154 ^ v7132)
  t322 = (v7161 * v7123)
  t323 = (v7168 ^ v6877)
  t324 = (v7190 - v6402)
  t325 = (v7224 + v7216)
  t326 = (v7234 + v3422)
  t327 = (v7236 + v6226)
  t328 = (v7244 + v6367)
  t329 = (v7268 + v7282)
  t330 = (v7327 * v7317)
  t331 = -(v7329)
  t332 = (v7339 * v7347)
  t333 = (v7329 + v7349)
  t334 = (v7317 - v7355)
  t335 = (v7371 - v7355)
  t336 = (v7349 + v7353)
  t337 = (v7381 - v7399)
  t338 = (v7389 + v7399)
  t339 = zext<?>(v7660)
  t340 = (v7652 + v7661)
  t341 = (v7652 | v7661)
  t342 = (v7665 - v7667)
  t343 = (v7674 & v7684)
  t344 = concat(0x0, (((~(v7709) & ~(v7713)) == 1) ? 0x1 : 0x0))
  t345 = (v7676 & v7684)
  t346 = zext<?>(v7732)
  t347 = (v7733 << 0x25)
  t348 = (v7741 | v7717)
  t349 = (v7800 - v7748)
  t350 = (v7816 - v7748)
  t351 = (v7970 - v7972)
  t352 = (v7982 | v7325)
  t353 = (v7991 * v7974)
  t354 = (v8073 + v7993)
  t355 = (v8043 - v8075)
  t356 = (v8083 + v8066)
  t357 = (v7993 + v8101)
  t358 = (v7974 - v8105)
  t359 = (v8121 - v8075)
  t360 = (v8123 - v8101)
  t361 = (v8101 + v8075)
  t362 = (v8252 - v8245)
  t363 = (v7984 * v8254)
  t364 = (v8245 + v8262)
  t365 = (v8268 - v8275)
  t366 = (v8291 + v8283)
  t367 = (v8262 + v8301)
  t368 = (v8254 - v8305)
  t369 = (v8393 - v8275)
  t370 = (v8399 - v8301)
  t371 = (v8301 + v8275)
  t372 = (v8506 >> 0x9)
  t373 = (v8541 - v8504)
  t374 = (v8557 * v8504)
  t375 = (v8559 - v8553)
  t376 = (v8553 + v8504)
  t377 = (v8604 - v8510)
  t378 = (v7914 - v8510)
  t379 = (v8722 * v8724)
  t380 = (v8724 - v8714)
  t381 = (v8738 * v8740)
  t382 = (v8748 - v8742)
  t383 = (v8752 * v8760)
  t384 = (v8742 + v8714)
  t385 = (v8742 + v8762)
  t386 = (v8730 - v8768)
  t387 = (v8726 - v8768)
  t388 = (v8784 - v8714)
  t389 = (v8792 - v8802)
  t390 = (v8776 - v8802)
  t391 = (v8762 + v8766)
  t392 = (v8840 + v8802)
  t393 = (v8883 * v8583)
  t394 = (v8889 * v8740)
  t395 = (v8895 + v8891)
  t396 = (v8897 * v8760)
  t397 = (v8913 - v8325)
  t398 = (v8915 + v8923)
  t399 = concat(extract<63:8>(v8911), ~(v5490))
  t400 = zext<?>(v8936)
  t401 = zext<?>(v8939)
  t402 = zext<?>(v8947)
  t403 = (v8948 * v8925)
  t404 = (v8325 + v8955)
  t405 = (v8885 - v8959)
  t406 = (v8967 + v8923)
  t407 = (v8989 - v8959)
  t408 = (v8999 + v8923)
  t409 = (v9015 - v8955)
  t410 = (v9093 + v9085)
  t411 = -(v9132)
  t412 = (v9142 | v8740)
  t413 = (v9144 * v9134)
  t414 = (v9132 + v9151)
  t415 = (v9163 - v9155)
  t416 = (v9134 - v9177)
  t417 = (v9193 - v9155)
  t418 = (v9335 + v6696)
  t419 = (v9371 + v9363)
  t420 = (v9436 * v6165)
  t421 = (v9438 + v3448)
  t422 = (v8891 - v8907)
  t423 = (v9458 + v9450)
  t424 = (v9450 - v9468)
  t425 = (v9480 + v9472)
  t426 = (v9502 + v9494)
  t427 = (v9524 + v9516)
  t428 = (v9538 + v9546)
  t429 = (v9548 + 0x2054f)
  t430 = (v8907 + v9442)
  t431 = (v9568 + v9468)
  t432 = (v9616 + v9608)
  t433 = (v9618 + v7292)
  t434 = (v9836 * v9834)
  t435 = (v9842 >> 0x20)
  t436 = (v9851 >> 0x3c)
  t437 = zext<?>(v9862)
  t438 = (v9860 >> (zext<64>(extract<7:0>(v9853)) & 0x3f))
  t439 = (v9865 ^ v9838)
  t440 = (v9872 * v9834)
  t441 = (v9879 ^ v9832)
  t442 = (v9830 << 0x9)
  t443 = (v9890 | v9666)
  t444 = zext<?>(v9905)
  t445 = (v9844 >> (zext<64>(extract<7:0>(v9853)) & 0x3f))
  t446 = (v9838 ^ v9908)
  t447 = (v9915 * v9834)
  t448 = (v9922 ^ v9832)
  t449 = (v9933 * v9883)
  t450 = -(v9935)
  t451 = (v9951 * v9883)
  t452 = -(v9953)
  t453 = (v9969 * v9883)
  t454 = -(v9971)
  t455 = (v9987 * v9883)
  t456 = -(v9989)
  t457 = (v10005 * v9926)
  t458 = (v10011 ^ v9832)
  t459 = (v10013 ^ v10007)
  t460 = (v10027 * v9883)
  t461 = (v10033 - v10029)
  t462 = extract<63:56>(v2059)
  t463 = extract<55:48>(v2059)
  t464 = extract<47:40>(v2059)
  t465 = extract<39:32>(v2059)
  t466 = extract<31:24>(v2059)
  t467 = extract<23:16>(v2059)
  t468 = extract<15:8>(v2059)
  t469 = extract<63:56>(v2050)
  t470 = extract<55:48>(v2050)
  t471 = extract<47:40>(v2050)
  t472 = extract<39:32>(v2050)
  t473 = extract<31:24>(v2050)
  t474 = extract<23:16>(v2050)
  t475 = extract<15:8>(v2050)
  t476 = extract<63:56>(v2056)
  t477 = extract<55:48>(v2056)
  t478 = extract<47:40>(v2056)
  t479 = extract<39:32>(v2056)
  t480 = extract<31:24>(v2056)
  t481 = extract<23:16>(v2056)
  t482 = extract<15:8>(v2056)
  t483 = extract<63:56>(v2048)
  t484 = extract<55:48>(v2048)
  t485 = extract<47:40>(v2048)
  t486 = extract<39:32>(v2048)
  t487 = extract<31:24>(v2048)
  t488 = extract<23:16>(v2048)
  t489 = extract<15:8>(v2048)
  t490 = extract<63:56>(v2049)
  t491 = extract<55:48>(v2049)
  t492 = extract<47:40>(v2049)
  t493 = extract<39:32>(v2049)
  t494 = extract<31:24>(v2049)
  t495 = extract<23:16>(v2049)
  t496 = extract<15:8>(v2049)
  t497 = extract<63:56>(v2055)
  t498 = extract<55:48>(v2055)
  t499 = extract<47:40>(v2055)
  t500 = extract<39:32>(v2055)
  t501 = extract<31:24>(v2055)
  t502 = extract<23:16>(v2055)
  t503 = extract<15:8>(v2055)
  t504 = extract<63:56>(v2054)
  t505 = extract<55:48>(v2054)
  t506 = extract<47:40>(v2054)
  t507 = extract<39:32>(v2054)
  t508 = extract<31:24>(v2054)
  t509 = extract<23:16>(v2054)
  t510 = extract<15:8>(v2054)
  t511 = extract<63:56>(v2051)
  t512 = extract<55:48>(v2051)
  t513 = extract<47:40>(v2051)
  t514 = extract<39:32>(v2051)
  t515 = extract<31:24>(v2051)
  t516 = extract<23:16>(v2051)
  t517 = extract<15:8>(v2051)
  t518 = extract<63:56>(v2247)
  t519 = extract<55:48>(v2247)
  t520 = extract<47:40>(v2247)
  t521 = extract<39:32>(v2247)
  t522 = extract<31:24>(v2247)
  t523 = extract<23:16>(v2247)
  t524 = extract<15:8>(v2247)
  t525 = extract<63:56>(v2058)
  t526 = extract<55:48>(v2058)
  t527 = extract<47:40>(v2058)
  t528 = extract<39:32>(v2058)
  t529 = extract<31:24>(v2058)
  t530 = extract<23:16>(v2058)
  t531 = extract<15:8>(v2058)
  t532 = extract<63:56>(v2053)
  t533 = extract<55:48>(v2053)
  t534 = extract<47:40>(v2053)
  t535 = extract<39:32>(v2053)
  t536 = extract<31:24>(v2053)
  t537 = extract<23:16>(v2053)
  t538 = extract<15:8>(v2053)
  t539 = extract<63:56>(v2057)
  t540 = extract<55:48>(v2057)
  t541 = extract<47:40>(v2057)
  t542 = extract<39:32>(v2057)
  t543 = extract<31:24>(v2057)
  t544 = extract<23:16>(v2057)
  t545 = extract<15:8>(v2057)
  t546 = extract<63:56>(v3347)
  t547 = extract<55:48>(v3347)
  t548 = extract<47:40>(v3347)
  t549 = extract<39:32>(v3347)
  t550 = extract<31:24>(v3347)
  t551 = extract<23:16>(v3347)
  t552 = extract<15:8>(v3347)
  t553 = extract<63:56>(v3364)
  t554 = extract<55:48>(v3364)
  t555 = extract<47:40>(v3364)
  t556 = extract<39:32>(v3364)
  t557 = extract<31:24>(v3364)
  t558 = extract<23:16>(v3364)
  t559 = extract<15:8>(v3364)
  t560 = (v3395 - v3391)
  t561 = extract<31:0>(v3384)
  t562 = (v3410 + zext<?>(v3404))
  t563 = extract<63:56>(v3435)
  t564 = extract<55:48>(v3435)
  t565 = extract<47:40>(v3435)
  t566 = extract<39:32>(v3435)
  t567 = extract<31:24>(v3435)
  t568 = extract<23:16>(v3435)
  t569 = extract<15:8>(v3435)
  t570 = extract<63:56>(v3461)
  t571 = extract<55:48>(v3461)
  t572 = extract<47:40>(v3461)
  t573 = extract<39:32>(v3461)
  t574 = extract<31:24>(v3461)
  t575 = extract<23:16>(v3461)
  t576 = extract<15:8>(v3461)
  t577 = extract<63:56>(v3474)
  t578 = extract<55:48>(v3474)
  t579 = extract<47:40>(v3474)
  t580 = extract<39:32>(v3474)
  t581 = extract<31:24>(v3474)
  t582 = extract<23:16>(v3474)
  t583 = extract<15:8>(v3474)
  t584 = extract<63:56>(v3487)
  t585 = extract<55:48>(v3487)
  t586 = extract<47:40>(v3487)
  t587 = extract<39:32>(v3487)
  t588 = extract<31:24>(v3487)
  t589 = extract<23:16>(v3487)
  t590 = extract<15:8>(v3487)
  t591 = extract<63:56>(v3500)
  t592 = extract<55:48>(v3500)
  t593 = extract<47:40>(v3500)
  t594 = extract<39:32>(v3500)
  t595 = extract<31:24>(v3500)
  t596 = extract<23:16>(v3500)
  t597 = extract<15:8>(v3500)
  t598 = extract<63:56>(v3513)
  t599 = extract<55:48>(v3513)
  t600 = extract<47:40>(v3513)
  t601 = extract<39:32>(v3513)
  t602 = extract<31:24>(v3513)
  t603 = extract<23:16>(v3513)
  t604 = extract<15:8>(v3513)
  t605 = extract<63:56>(v3526)
  t606 = extract<55:48>(v3526)
  t607 = extract<47:40>(v3526)
  t608 = extract<39:32>(v3526)
  t609 = extract<31:24>(v3526)
  t610 = extract<23:16>(v3526)
  t611 = extract<15:8>(v3526)
  t612 = extract<63:56>(v3552)
  t613 = extract<55:48>(v3552)
  t614 = extract<47:40>(v3552)
  t615 = extract<39:32>(v3552)
  t616 = extract<31:24>(v3552)
  t617 = extract<23:16>(v3552)
  t618 = extract<15:8>(v3552)
  t619 = extract<63:56>(v3565)
  t620 = extract<55:48>(v3565)
  t621 = extract<47:40>(v3565)
  t622 = extract<39:32>(v3565)
  t623 = extract<31:24>(v3565)
  t624 = extract<23:16>(v3565)
  t625 = extract<15:8>(v3565)
  t626 = extract<63:56>(v3578)
  t627 = extract<55:48>(v3578)
  t628 = extract<47:40>(v3578)
  t629 = extract<39:32>(v3578)
  t630 = extract<31:24>(v3578)
  t631 = extract<23:16>(v3578)
  t632 = extract<15:8>(v3578)
  t633 = (v4105 - v3364)
  t634 = (v4120 + zext<?>(v4114))
  t635 = (v4150 - v4146)
  t636 = (extract<31:0>(v3384) + zext<?>(v4159))
  t637 = extract<63:56>(v4181)
  t638 = extract<55:48>(v4181)
  t639 = extract<47:40>(v4181)
  t640 = extract<39:32>(v4181)
  t641 = extract<31:24>(v4181)
  t642 = extract<23:16>(v4181)
  t643 = extract<15:8>(v4181)
  t644 = extract<63:56>(v4307)
  t645 = extract<55:48>(v4307)
  t646 = extract<47:40>(v4307)
  t647 = extract<39:32>(v4307)
  t648 = extract<31:24>(v4307)
  t649 = extract<23:16>(v4307)
  t650 = extract<15:8>(v4307)
  t651 = extract<63:56>(v4337)
  t652 = extract<55:48>(v4337)
  t653 = extract<47:40>(v4337)
  t654 = extract<39:32>(v4337)
  t655 = extract<31:24>(v4337)
  t656 = extract<23:16>(v4337)
  t657 = extract<15:8>(v4337)
  t658 = extract<63:56>(v4363)
  t659 = extract<55:48>(v4363)
  t660 = extract<47:40>(v4363)
  t661 = extract<39:32>(v4363)
  t662 = extract<31:24>(v4363)
  t663 = extract<23:16>(v4363)
  t664 = extract<15:8>(v4363)
  t665 = (v4375 - 0x1)
  t666 = ((extract<31:0>(v4339) + 0xffffffff) + zext<?>(v4418))
  t667 = (v4424 - extract<31:0>(v4354))
  t668 = (v4442 - v4375)
  t669 = (v4433 + zext<?>(v4451))
  t670 = extract<63:56>(v4139)
  t671 = extract<55:48>(v4139)
  t672 = extract<47:40>(v4139)
  t673 = extract<39:32>(v4139)
  t674 = extract<31:24>(v4139)
  t675 = extract<23:16>(v4139)
  t676 = extract<15:8>(v4139)
  t677 = (v4457 >> 0x16)
  t678 = (v4479 & 0x1)
  t679 = (extract<31:0>(v4504) ^ extract<31:0>(v4495))
  t680 = extract<31:0>(v4495)
  t681 = (((extract<7:0>(v4495) ^ (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487))))) & extract<7:0>(v4511)) ^ (((v4830 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4495) ^ extract<7:0>(v4487)) & extract<7:0>(v4511)) ^ extract<7:0>(v4487)))))
  t682 = zext<?>(v4912)
  t683 = -(v4977)
  t684 = (extract<31:0>(v4940) + zext<?>(v5003))
  t685 = (v4968 - 0x1)
  t686 = ((v5009 + 0xffffffff) + zext<?>(v5020))
  t687 = (v5026 - extract<31:0>(v4949))
  t688 = (v5035 + 0xffffffff)
  t689 = (v5073 >> 0x1a)
  t690 = (v5098 & 0x1)
  t691 = (v5035 >> 0x1a)
  t692 = (v5114 & 0x1)
  t693 = extract<63:56>(v5143)
  t694 = extract<55:48>(v5143)
  t695 = extract<47:40>(v5143)
  t696 = extract<39:32>(v5143)
  t697 = extract<31:24>(v5143)
  t698 = extract<23:16>(v5143)
  t699 = extract<15:8>(v5143)
  t700 = (((extract<7:0>(v5122) ^ (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106))))) & extract<7:0>(v5122)) ^ (((v5432 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5122) ^ extract<7:0>(v5106)) & extract<7:0>(v5122)) ^ extract<7:0>(v5106)))))
  t701 = zext<?>(v5490)
  t702 = extract<63:56>(v5492)
  t703 = extract<55:48>(v5492)
  t704 = extract<47:40>(v5492)
  t705 = extract<39:32>(v5492)
  t706 = extract<31:24>(v5491)
  t707 = extract<23:16>(v5491)
  t708 = extract<15:8>(v5491)
  t709 = extract<63:56>(v5509)
  t710 = extract<55:48>(v5509)
  t711 = extract<47:40>(v5509)
  t712 = extract<39:32>(v5509)
  t713 = extract<31:24>(v5509)
  t714 = extract<23:16>(v5509)
  t715 = extract<15:8>(v5509)
  t716 = (v5476 - v5465)
  t717 = ((extract<31:0>(v5544) + extract<31:0>(v5535)) + zext<?>(v5553))
  t718 = extract<63:56>(v4922)
  t719 = extract<55:48>(v4922)
  t720 = extract<47:40>(v4922)
  t721 = extract<39:32>(v4922)
  t722 = extract<31:24>(v4913)
  t723 = extract<23:16>(v4913)
  t724 = extract<15:8>(v4913)
  t725 = extract<63:56>(v5725)
  t726 = extract<55:48>(v5725)
  t727 = extract<47:40>(v5725)
  t728 = extract<39:32>(v5725)
  t729 = extract<31:24>(v5725)
  t730 = extract<23:16>(v5725)
  t731 = extract<15:8>(v5725)
  t732 = extract<63:56>(v4936)
  t733 = extract<55:48>(v4936)
  t734 = extract<47:40>(v4936)
  t735 = extract<39:32>(v4936)
  t736 = extract<31:24>(v4936)
  t737 = extract<23:16>(v4936)
  t738 = extract<15:8>(v4936)
  t739 = (v6096 - v6103)
  t740 = (extract<31:0>(v6122) & extract<31:0>(v6043))
  t741 = extract<63:56>(v6165)
  t742 = extract<55:48>(v6165)
  t743 = extract<47:40>(v6165)
  t744 = extract<39:32>(v6165)
  t745 = extract<31:24>(v6164)
  t746 = extract<23:16>(v6164)
  t747 = extract<15:8>(v6164)
  t748 = extract<63:56>(v6201)
  t749 = extract<55:48>(v6201)
  t750 = extract<47:40>(v6201)
  t751 = extract<39:32>(v6201)
  t752 = extract<31:24>(v6201)
  t753 = extract<23:16>(v6201)
  t754 = extract<15:8>(v6201)
  t755 = extract<63:56>(v6226)
  t756 = extract<55:48>(v6226)
  t757 = extract<47:40>(v6226)
  t758 = extract<39:32>(v6226)
  t759 = extract<31:24>(v6226)
  t760 = extract<23:16>(v6226)
  t761 = extract<15:8>(v6226)
  t762 = extract<63:56>(v6367)
  t763 = extract<55:48>(v6367)
  t764 = extract<47:40>(v6367)
  t765 = extract<39:32>(v6367)
  t766 = extract<31:24>(v6367)
  t767 = extract<23:16>(v6367)
  t768 = extract<15:8>(v6367)
  t769 = (v6424 - v6431)
  t770 = (v6508 - v6515)
  t771 = extract<63:56>(v6307)
  t772 = extract<55:48>(v6307)
  t773 = extract<47:40>(v6307)
  t774 = extract<39:32>(v6307)
  t775 = extract<31:24>(v6307)
  t776 = extract<23:16>(v6307)
  t777 = extract<15:8>(v6307)
  t778 = (v6596 - v6603)
  t779 = (extract<31:0>(v6615) & extract<31:0>(v6532))
  t780 = extract<63:56>(v6696)
  t781 = extract<55:48>(v6696)
  t782 = extract<47:40>(v6696)
  t783 = extract<39:32>(v6696)
  t784 = extract<31:24>(v6696)
  t785 = extract<23:16>(v6696)
  t786 = extract<15:8>(v6696)
  t787 = (v6909 - v6916)
  t788 = extract<63:56>(v6975)
  t789 = extract<55:48>(v6975)
  t790 = extract<47:40>(v6975)
  t791 = extract<39:32>(v6975)
  t792 = extract<31:24>(v6975)
  t793 = extract<23:16>(v6975)
  t794 = extract<15:8>(v6975)
  t795 = (v7008 - v7015)
  t796 = (v7085 - v7092)
  t797 = (extract<31:0>(v7104) & extract<31:0>(v7032))
  t798 = extract<63:56>(v7172)
  t799 = extract<55:48>(v7172)
  t800 = extract<47:40>(v7172)
  t801 = extract<39:32>(v7172)
  t802 = extract<31:24>(v7172)
  t803 = extract<23:16>(v7172)
  t804 = extract<15:8>(v7172)
  t805 = extract<63:56>(v7292)
  t806 = extract<55:48>(v7292)
  t807 = extract<47:40>(v7292)
  t808 = extract<39:32>(v7292)
  t809 = extract<31:24>(v7292)
  t810 = extract<23:16>(v7292)
  t811 = extract<15:8>(v7292)
  t812 = extract<63:56>(v7300)
  t813 = extract<55:48>(v7300)
  t814 = extract<47:40>(v7300)
  t815 = extract<39:32>(v7300)
  t816 = extract<31:24>(v7300)
  t817 = extract<23:16>(v7300)
  t818 = extract<15:8>(v7300)
  t819 = extract<63:56>(v7498)
  t820 = extract<55:48>(v7498)
  t821 = extract<47:40>(v7498)
  t822 = extract<39:32>(v7498)
  t823 = extract<31:24>(v7498)
  t824 = extract<23:16>(v7498)
  t825 = extract<15:8>(v7498)
  t826 = extract<31:0>(v3500)
  t827 = (v7686 - v7693)
  t828 = (v7693 - v7717)
  t829 = (extract<31:0>(v7715) - zext<?>(v7726))
  t830 = extract<63:56>(v7874)
  t831 = extract<55:48>(v7874)
  t832 = extract<47:40>(v7874)
  t833 = extract<39:32>(v7874)
  t834 = extract<31:24>(v7874)
  t835 = extract<23:16>(v7874)
  t836 = extract<15:8>(v7874)
  t837 = extract<63:56>(v8203)
  t838 = extract<55:48>(v8203)
  t839 = extract<47:40>(v8203)
  t840 = extract<39:32>(v8203)
  t841 = extract<31:24>(v8203)
  t842 = extract<23:16>(v8203)
  t843 = extract<15:8>(v8203)
  t844 = extract<63:56>(v8481)
  t845 = extract<55:48>(v8481)
  t846 = extract<47:40>(v8481)
  t847 = extract<39:32>(v8481)
  t848 = extract<31:24>(v8481)
  t849 = extract<23:16>(v8481)
  t850 = extract<15:8>(v8481)
  t851 = extract<63:56>(v8395)
  t852 = extract<55:48>(v8395)
  t853 = extract<47:40>(v8395)
  t854 = extract<39:32>(v8395)
  t855 = extract<31:24>(v8395)
  t856 = extract<23:16>(v8395)
  t857 = extract<15:8>(v8395)
  t858 = extract<63:56>(v8585)
  t859 = extract<55:48>(v8585)
  t860 = extract<47:40>(v8585)
  t861 = extract<39:32>(v8585)
  t862 = extract<31:24>(v8585)
  t863 = extract<23:16>(v8585)
  t864 = extract<15:8>(v8585)
  t865 = extract<63:56>(v8670)
  t866 = extract<55:48>(v8670)
  t867 = extract<47:40>(v8670)
  t868 = extract<39:32>(v8670)
  t869 = extract<31:24>(v8670)
  t870 = extract<23:16>(v8670)
  t871 = extract<15:8>(v8670)
  t872 = extract<63:56>(v8864)
  t873 = extract<55:48>(v8864)
  t874 = extract<47:40>(v8864)
  t875 = extract<39:32>(v8864)
  t876 = extract<31:24>(v8864)
  t877 = extract<23:16>(v8864)
  t878 = extract<15:8>(v8864)
  t879 = ~(v5490)
  t880 = zext<?>(v8935)
  t881 = (v8936 & v6164)
  t882 = (v8939 | 0x1)
  t883 = extract<63:56>(v9109)
  t884 = extract<55:48>(v9109)
  t885 = extract<47:40>(v9109)
  t886 = extract<39:32>(v9109)
  t887 = extract<31:24>(v9109)
  t888 = extract<23:16>(v9109)
  t889 = extract<15:8>(v9109)
  t890 = extract<63:56>(v9273)
  t891 = extract<55:48>(v9273)
  t892 = extract<47:40>(v9273)
  t893 = extract<39:32>(v9273)
  t894 = extract<31:24>(v9273)
  t895 = extract<23:16>(v9273)
  t896 = extract<15:8>(v9273)
  t897 = extract<63:56>(v9310)
  t898 = extract<55:48>(v9310)
  t899 = extract<47:40>(v9310)
  t900 = extract<39:32>(v9310)
  t901 = extract<31:24>(v9310)
  t902 = extract<23:16>(v9310)
  t903 = extract<15:8>(v9310)
  t904 = extract<63:56>(v9682)
  t905 = extract<55:48>(v9682)
  t906 = extract<47:40>(v9682)
  t907 = extract<39:32>(v9682)
  t908 = extract<31:24>(v9682)
  t909 = extract<23:16>(v9682)
  t910 = extract<15:8>(v9682)
  t911 = extract<63:56>(v9686)
  t912 = extract<55:48>(v9686)
  t913 = extract<47:40>(v9686)
  t914 = extract<39:32>(v9686)
  t915 = extract<31:24>(v9686)
  t916 = extract<23:16>(v9686)
  t917 = extract<15:8>(v9686)
  t918 = extract<63:56>(v9706)
  t919 = extract<55:48>(v9706)
  t920 = extract<47:40>(v9706)
  t921 = extract<39:32>(v9706)
  t922 = extract<31:24>(v9706)
  t923 = extract<23:16>(v9706)
  t924 = extract<15:8>(v9706)
  t925 = extract<63:56>(v9702)
  t926 = extract<55:48>(v9702)
  t927 = extract<47:40>(v9702)
  t928 = extract<39:32>(v9702)
  t929 = extract<31:24>(v9702)
  t930 = extract<23:16>(v9702)
  t931 = extract<15:8>(v9702)
  t932 = extract<63:56>(v9660)
  t933 = extract<55:48>(v9660)
  t934 = extract<47:40>(v9660)
  t935 = extract<39:32>(v9660)
  t936 = extract<31:24>(v9660)
  t937 = extract<23:16>(v9660)
  t938 = extract<15:8>(v9660)
  t939 = extract<63:56>(v9694)
  t940 = extract<55:48>(v9694)
  t941 = extract<47:40>(v9694)
  t942 = extract<39:32>(v9694)
  t943 = extract<31:24>(v9694)
  t944 = extract<23:16>(v9694)
  t945 = extract<15:8>(v9694)
  t946 = extract<31:0>(v9853)
  t947 = extract<7:0>(v10029)
  t948 = (0x2 * extract<7:0>(v10029))
  t949 = (0x3 * extract<7:0>(v10029))
  t950 = (0x4 * extract<7:0>(v10029))
  t951 = (0x5 * extract<7:0>(v10029))
  t952 = (0x6 * extract<7:0>(v10029))
  t953 = (0x7 * extract<7:0>(v10029))
  t954 = (0x8 * extract<7:0>(v10029))
  t955 = (0x9 * extract<7:0>(v10029))
  t956 = (0xa * extract<7:0>(v10029))
  t957 = (0xb * extract<7:0>(v10029))
  t958 = (0xc * extract<7:0>(v10029))
  t959 = (0xd * extract<7:0>(v10029))
  t960 = (0xe * extract<7:0>(v10029))
  t961 = (0xf * extract<7:0>(v10029))
  t962 = (0x10 * extract<7:0>(v10029))
  t963 = (0x11 * extract<7:0>(v10029))
  t964 = (0x12 * extract<7:0>(v10029))
  t965 = (0x13 * extract<7:0>(v10029))
  t966 = (0x14 * extract<7:0>(v10029))
  t967 = (0x15 * extract<7:0>(v10029))
  t968 = (0x16 * extract<7:0>(v10029))
  t969 = (0x17 * extract<7:0>(v10029))
  t970 = (0x18 * extract<7:0>(v10029))
  t971 = (0x19 * extract<7:0>(v10029))
  t972 = (0x1a * extract<7:0>(v10029))
  t973 = (0x1b * extract<7:0>(v10029))
  t974 = (0x1c * extract<7:0>(v10029))
  t975 = (0x1d * extract<7:0>(v10029))
  t976 = (0x1e * extract<7:0>(v10029))
  t977 = (0x1f * extract<7:0>(v10029))
  t978 = (0x20 * extract<7:0>(v10029))
  t979 = (0x21 * extract<7:0>(v10029))
  t980 = (0x22 * extract<7:0>(v10029))
  t981 = (0x23 * extract<7:0>(v10029))
  t982 = (0x24 * extract<7:0>(v10029))
  t983 = (0x25 * extract<7:0>(v10029))
  t984 = (0x26 * extract<7:0>(v10029))
  t985 = (0x27 * extract<7:0>(v10029))
  t986 = (0x28 * extract<7:0>(v10029))
  t987 = (0x29 * extract<7:0>(v10029))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801435ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b4038a: mov rbp, rsp
    rbp = v2770;

    // 0x180b40394: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180b4039c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180b403a4: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180b403c3: mov rdi, rsi
    rdi = v2809;

    // 0x180b403e1: mov r8, rcx
    r8 = v2794;

    // 0x180b403e4: mov r10, rcx
    r10 = v2794;

    // 0x180b403e7: xor r8, rsi
    r8 = v2840;

    // 0x180b403ee: mov rcx, r8
    rcx = v2853;

    // 0x180b403f5: mov r9, r8
    r9 = v2853;

    // 0x180b40402: mov r14, r9
    r14 = v2882;

    // 0x180b4040f: mov r9, r10
    r9 = v2844;

    // 0x180b40412: mov rbx, r10
    rbx = v2844;

    // 0x180b40415: xor r9, r8
    r9 = v2891;

    // 0x180b4041c: mov rcx, r9
    rcx = v2904;

    // 0x180b40423: mov r10, r9
    r10 = v2904;

    // 0x180b4045e: mov r9, rbx
    r9 = v2895;

    // 0x180b40461: xor r9, rsi
    r9 = v2984;

    // 0x180b40468: mov rcx, r9
    rcx = v2995;

    // 0x180b4046f: mov r10, r9
    r10 = v2995;

    // 0x180b40483: mov r15, r14
    r15 = v2933;

    // 0x180b404a6: or rcx, r8
    rcx = v2964;

    // 0x180b404b7: mov r9, rbx
    r9 = v2895;

    // 0x180b404ba: mov r14, rbx
    r14 = v2895;

    // 0x180b404c4: xor r9, r8
    r9 = v3100;

    // 0x180b404cb: mov rcx, r9
    rcx = v3124;

    // 0x180b404d2: mov r10, r9
    r10 = v3124;

    // 0x180b404d9: shr r10, cl
    r10 = v3139;

    // 0x180b40512: imul rsi, r15
    rsi = v3212;

    // 0x180b4054f: mov r11, r8
    r11 = v3278;

    // 0x180b40552: mov rcx, r8
    rcx = v3278;

    // 0x180b4056c: add rdx, rax
    rdx = v3327;

    // 0x180b4056f: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180b40582: mov rax, r8
    rax = v3347;

    // 0x180b40585: and rax, r13
    rax = t1;

    // 0x180b4058c: mov rbx, r8
    rbx = v3347;

    // 0x180b4058f: shr rbx, 0x25
    rbx = t2;

    // 0x180b40598: lea r9, [r8 + rsi]
    r9 = t3;

    // 0x180b4059c: and r9, r13
    r9 = t4;

    // 0x180b405a2: mov esi, ebx
    rsi = t5;

    // 0x180b405a4: adc esi, 0
    rsi = t6;

    // 0x180b405a7: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x180b405b2: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x180b405be: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180b405ca: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180b405d6: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180b405e5: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180b405f4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b40603: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x180b40612: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180b4062d: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180b4063c: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180b4064b: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180b40668: shl rsi, 0x25
    rsi = t7;

    // 0x180b4066c: or rsi, r9
    rsi = t8;

    // 0x180b40676: sub rdx, rsi
    rdx = t9;

    // 0x180b40679: mov rax, r15
    rax = v3205;

    // 0x180b4067c: imul rdx, r15
    rdx = v3620;

    // 0x180b40680: mov r9, rcx
    r9 = v3282;

    // 0x180b40683: mov r15, rcx
    r15 = v3282;

    // 0x180b40686: sub r9, rsi
    r9 = t10;

    // 0x180b40689: add rsi, rdx
    rsi = t11;

    // 0x180b4068c: sub r9, rdx
    r9 = t12;

    // 0x180b40693: mov rdx, qword ptr [r9 + rsi]
    rdx = v3104;

    // 0x180b406a4: add rsi, rsi
    rsi = v3670;

    // 0x180b406a7: mov r8, rdx
    r8 = v3666;

    // 0x180b406aa: sub r8, rsi
    r8 = v3685;

    // 0x180b406ad: mov r14, rdx
    r14 = v3666;

    // 0x180b406b4: mov rsi, rdx
    rsi = v3666;

    // 0x180b406ce: add rdx, rsi
    rdx = v3728;

    // 0x180b406de: add rsi, r8
    rsi = v3728;

    // 0x180b406e4: mov rcx, r13
    rcx = v3360;

    // 0x180b40705: lea r10, [rdx + r8]
    r10 = v3805;

    // 0x180b4070d: add r8, rdx
    r8 = v3805;

    // 0x180b40752: mov rsi, r13
    rsi = v3919;

    // 0x180b40758: imul rsi, rax
    rsi = v3923;

    // 0x180b4077b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2796;

    // 0x180b407a8: mov r9, qword ptr [rbp - 0x18]
    r9 = v2809;

    // 0x180b407b4: mov r14, rax
    r14 = v3628;

    // 0x180b407b7: mov r10, rax
    r10 = v3628;

    // 0x180b407ba: imul r14, rdx
    r14 = v4039;

    // 0x180b407cf: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3347;

    // 0x180b407d3: lea rdx, [rsi + 0x120]
    rdx = t13;

    // 0x180b407da: mov rax, rcx
    rax = v3777;

    // 0x180b407dd: and rdx, rcx
    rdx = t14;

    // 0x180b407e4: mov r8d, ebx
    r8 = t15;

    // 0x180b407e7: adc r8d, 0
    r8 = t16;

    // 0x180b407eb: shl r8, 0x25
    r8 = t17;

    // 0x180b407ef: or r8, rdx
    r8 = t18;

    // 0x180b407f7: lea rdx, [rsi + rcx]
    rdx = t19;

    // 0x180b407fb: and rdx, rax
    rdx = t20;

    // 0x180b40801: adc ebx, 0
    rbx = t21;

    // 0x180b40804: shl rbx, 0x25
    rbx = t22;

    // 0x180b40808: or rbx, rdx
    rbx = t23;

    // 0x180b40830: mov rax, r13
    rax = v3919;

    // 0x180b40833: mov rcx, rbx
    rcx = v4181;

    // 0x180b4083a: sub r13, rbx
    r13 = t24;

    // 0x180b4083d: mov rbx, r10
    rbx = v4054;

    // 0x180b40844: imul r13, r10
    r13 = v4252;

    // 0x180b4084f: sub r10, rcx
    r10 = t25;

    // 0x180b40852: sub r10, r13
    r10 = t26;

    // 0x180b40859: sub rax, r8
    rax = t27;

    // 0x180b4085c: imul rax, rbx
    rax = v4299;

    // 0x180b40874: imul rax, qword ptr [rbp - 0xa0]
    rax = t28;

    // 0x180b4087c: mov rsi, rax
    rsi = v4331;

    // 0x180b4087f: mov rdi, rax
    rdi = v4331;

    // 0x180b40882: shr rsi, 0x29
    rsi = t29;

    // 0x180b40890: imul rax, qword ptr [rbp - 0x50]
    rax = t30;

    // 0x180b40895: mov rdx, rax
    rdx = v4348;

    // 0x180b40898: shr rdx, 0x29
    rdx = t31;

    // 0x180b4089c: mov r9, rax
    r9 = v4348;

    // 0x180b4089f: mov rbx, rax
    rbx = v4348;

    // 0x180b408a2: neg r9
    r9 = t32;

    // 0x180b408af: and r9, rcx
    r9 = t33;

    // 0x180b408b2: mov rax, rdi
    rax = v4337;

    // 0x180b408b5: mov r15, rdi
    r15 = v4337;

    // 0x180b408bf: sub rax, rbx
    rax = t34;

    // 0x180b408ca: adc esi, -1
    rsi = t35;

    // 0x180b408cd: sub esi, edx
    rsi = t36;

    // 0x180b408cf: and rax, rcx
    rax = t37;

    // 0x180b408d5: adc esi, 0
    rsi = t38;

    // 0x180b408dc: mov ecx, esi
    rcx = t38;

    // 0x180b408de: shr ecx, 0x16
    rcx = t39;

    // 0x180b408e1: and ecx, 1
    rcx = t40;

    // 0x180b408e4: shr r15, 0x3f
    r15 = t41;

    // 0x180b408e8: mov r14, rbx
    r14 = v4363;

    // 0x180b408eb: shr r14, 0x3f
    r14 = t42;

    // 0x180b408ef: xor r14d, r15d
    r14 = t43;

    // 0x180b408f2: mov ebx, r15d
    rbx = t44;

    // 0x180b408f5: xor bl, cl
    rbx = t45;

    // 0x180b408f7: and bl, r14b
    rbx = t46;

    // 0x180b408fa: xor bl, cl
    rbx = t47;

    // 0x180b408fc: shl rsi, 0x29
    rsi = t48;

    // 0x180b40900: or rsi, rax
    rsi = t49;

    // 0x180b4090d: mov rdx, rsi
    rdx = v4550;

    // 0x180b40910: xor rdx, r9
    rdx = t50;

    // 0x180b40913: imul rdx, r9
    rdx = t51;

    // 0x180b40917: mov rcx, rdx
    rcx = v4568;

    // 0x180b4091a: shr rcx, 0x3c
    rcx = t52;

    // 0x180b4091e: mov rax, rdx
    rax = v4568;

    // 0x180b40921: shr rax, 0x20
    rax = t53;

    // 0x180b40925: shr rax, cl
    rax = t54;

    // 0x180b40928: xor rax, rdx
    rax = t55;

    // 0x180b40939: mov r12, rsi
    r12 = v4550;

    // 0x180b4093c: xor r12, rdi
    r12 = t56;

    // 0x180b4093f: imul r12, rdi
    r12 = t57;

    // 0x180b40943: mov rcx, r12
    rcx = v4626;

    // 0x180b40946: shr rcx, 0x3c
    rcx = t58;

    // 0x180b4094a: mov rdx, r12
    rdx = v4626;

    // 0x180b4094d: shr rdx, 0x20
    rdx = t59;

    // 0x180b40951: shr rdx, cl
    rdx = t60;

    // 0x180b40954: imul rax, r9
    rax = t61;

    // 0x180b40958: xor rdx, r12
    rdx = t62;

    // 0x180b4095b: imul rdx, rdi
    rdx = t63;

    // 0x180b4095f: xor rax, rdx
    rax = t64;

    // 0x180b4096c: mov rdi, rsi
    rdi = v4550;

    // 0x180b4096f: xor rdi, r12
    rdi = t65;

    // 0x180b40972: imul rdi, r12
    rdi = t66;

    // 0x180b40976: mov rcx, rdi
    rcx = v4688;

    // 0x180b40979: shr rcx, 0x3c
    rcx = t67;

    // 0x180b4097d: mov r9, rdi
    r9 = v4688;

    // 0x180b40980: shr r9, 0x20
    r9 = t68;

    // 0x180b40984: shr r9, cl
    r9 = t69;

    // 0x180b40991: xor rcx, rax
    rcx = t70;

    // 0x180b40994: xor r9, rdi
    r9 = t71;

    // 0x180b40997: imul r9, r12
    r9 = t72;

    // 0x180b4099b: xor r9, rdx
    r9 = t73;

    // 0x180b409a8: xor rax, r9
    rax = t74;

    // 0x180b409ab: or rax, rcx
    rax = t75;

    // 0x180b409b8: xor rsi, rdi
    rsi = t76;

    // 0x180b409bb: imul rsi, rdi
    rsi = t77;

    // 0x180b409bf: mov rcx, rsi
    rcx = v4769;

    // 0x180b409c2: shr rcx, 0x3c
    rcx = t78;

    // 0x180b409c6: mov r9, rsi
    r9 = v4769;

    // 0x180b409c9: shr r9, 0x20
    r9 = t79;

    // 0x180b409cd: shr r9, cl
    r9 = t80;

    // 0x180b409d0: xor r9, rsi
    r9 = t81;

    // 0x180b409d3: imul r9, rdi
    r9 = t82;

    // 0x180b409d7: xor r9, rdx
    r9 = t83;

    // 0x180b409e4: xor rcx, r9
    rcx = t84;

    // 0x180b409e7: or rcx, rax
    rcx = t85;

    // 0x180b409ea: mov rax, qword ptr [rbp - 0x80]
    rax = v4181;

    // 0x180b409ee: lea rax, [r13 + rax]
    rax = t86;

    // 0x180b409f3: mov rax, qword ptr [r10 + rax]
    rax = v4139;

    // 0x180b409f7: not bl
    rbx = t87;

    // 0x180b409f9: setne cl
    rcx = t88;

    // 0x180b409fc: and cl, bl
    rcx = t89;

    // 0x180b409fe: xor r15b, cl
    r15 = t90;

    // 0x180b40a01: and r15b, r14b
    r15 = t91;

    // 0x180b40a04: mov r14, qword ptr [rbp - 8]
    r14 = v2792;

    // 0x180b40a08: mov rdx, r14
    rdx = v4863;

    // 0x180b40a0b: sub rdx, r8
    rdx = t92;

    // 0x180b40a0e: add rdx, qword ptr [rbp - 0x58]
    rdx = t93;

    // 0x180b40a12: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4307;

    // 0x180b40a19: lea rsi, [rdi + r8]
    rsi = t94;

    // 0x180b40a1d: sub rdx, rdi
    rdx = t95;

    // 0x180b40a2a: add rdi, rdx
    rdi = t96;

    // 0x180b40a2d: xor r15b, cl
    r15 = t97;

    // 0x180b40a30: movzx ecx, r15b
    rcx = t98;

    // 0x180b40a34: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4218;

    // 0x180b40a38: imul rdx, rcx
    rdx = t99;

    // 0x180b40a3c: mov r15, rcx
    r15 = v4914;

    // 0x180b40a3f: add rdi, rdx
    rdi = t100;

    // 0x180b40a47: mov r11, qword ptr [rdi + rsi]
    r11 = v4139;

    // 0x180b40a4b: mov r8, rax
    r8 = v4836;

    // 0x180b40a4e: shr r8, 0x25
    r8 = t101;

    // 0x180b40a52: mov rdx, r11
    rdx = v4936;

    // 0x180b40a55: shr rdx, 0x25
    rdx = t102;

    // 0x180b40a59: mov rsi, r11
    rsi = v4936;

    // 0x180b40a5c: neg rsi
    rsi = t103;

    // 0x180b40a69: and rsi, r9
    rsi = t104;

    // 0x180b40a6c: mov rdi, rax
    rdi = v4836;

    // 0x180b40a6f: and rdi, r9
    rdi = t105;

    // 0x180b40a75: mov rcx, rax
    rcx = v4984;

    // 0x180b40a7e: adc r8d, 0
    r8 = t106;

    // 0x180b40a86: adc r8d, -1
    r8 = t107;

    // 0x180b40a8a: sub r8d, edx
    r8 = t108;

    // 0x180b40a97: add rdx, rax
    rdx = v5044;

    // 0x180b40aa0: mov esi, r8d
    rsi = t108;

    // 0x180b40aa3: mov rdi, r8
    rdi = v5036;

    // 0x180b40aa6: adc esi, -1
    rsi = t109;

    // 0x180b40aa9: mov eax, edi
    rax = t108;

    // 0x180b40aab: shl rdi, 0x25
    rdi = t110;

    // 0x180b40aaf: or rdi, rcx
    rdi = v5084;

    // 0x180b40ab2: shr esi, 0x1a
    rsi = t111;

    // 0x180b40ab5: and esi, 1
    rsi = t112;

    // 0x180b40ab8: shr eax, 0x1a
    rax = t113;

    // 0x180b40abb: and eax, 1
    rax = t114;

    // 0x180b40abe: mov edx, eax
    rdx = t114;

    // 0x180b40ac0: xor dl, sil
    rdx = t115;

    // 0x180b40acd: mov r9, rdi
    r9 = v5091;

    // 0x180b40ad0: mov r10, rdi
    r10 = v5091;

    // 0x180b40ad3: xor r9, r8
    r9 = t116;

    // 0x180b40ad6: imul r9, r8
    r9 = t117;

    // 0x180b40ada: mov rcx, r9
    rcx = v5152;

    // 0x180b40add: shr rcx, 0x3c
    rcx = t118;

    // 0x180b40ae1: mov rdi, r9
    rdi = v5152;

    // 0x180b40ae4: shr rdi, 0x20
    rdi = t119;

    // 0x180b40ae8: shr rdi, cl
    rdi = t120;

    // 0x180b40aeb: and dl, al
    rdx = t121;

    // 0x180b40aed: xor dl, sil
    rdx = t122;

    // 0x180b40af0: xor rdi, r9
    rdi = t123;

    // 0x180b40af3: imul rdi, r8
    rdi = t124;

    // 0x180b40b01: mov r9, r10
    r9 = v5143;

    // 0x180b40b04: xor r9, r8
    r9 = t125;

    // 0x180b40b07: imul r9, r8
    r9 = t126;

    // 0x180b40b0b: mov rcx, r9
    rcx = v5217;

    // 0x180b40b0e: shr rcx, 0x3c
    rcx = t127;

    // 0x180b40b12: mov rsi, r9
    rsi = v5217;

    // 0x180b40b15: shr rsi, 0x20
    rsi = t128;

    // 0x180b40b19: shr rsi, cl
    rsi = t129;

    // 0x180b40b1c: xor rsi, r9
    rsi = t130;

    // 0x180b40b1f: imul rsi, r8
    rsi = t131;

    // 0x180b40b23: xor rdi, rsi
    rdi = t132;

    // 0x180b40b30: mov r9, r10
    r9 = v5143;

    // 0x180b40b33: mov rbx, r10
    rbx = v5143;

    // 0x180b40b3d: xor r9, r8
    r9 = t133;

    // 0x180b40b40: imul r9, r8
    r9 = t134;

    // 0x180b40b44: mov rcx, r9
    rcx = v5288;

    // 0x180b40b47: shr rcx, 0x3c
    rcx = t135;

    // 0x180b40b4b: mov r10, r9
    r10 = v5288;

    // 0x180b40b4e: shr r10, 0x20
    r10 = t136;

    // 0x180b40b52: shr r10, cl
    r10 = t137;

    // 0x180b40b5f: xor rcx, rdi
    rcx = t138;

    // 0x180b40b62: xor r10, r9
    r10 = t139;

    // 0x180b40b65: imul r10, r8
    r10 = t140;

    // 0x180b40b69: xor r10, rsi
    r10 = t141;

    // 0x180b40b76: xor rdi, r10
    rdi = t142;

    // 0x180b40b79: or rdi, rcx
    rdi = t143;

    // 0x180b40b86: mov r9, rbx
    r9 = v5268;

    // 0x180b40b89: xor r9, r8
    r9 = t144;

    // 0x180b40b8c: imul r9, r8
    r9 = t145;

    // 0x180b40b90: mov rcx, r9
    rcx = v5371;

    // 0x180b40b93: shr rcx, 0x3c
    rcx = t146;

    // 0x180b40b97: mov r10, r9
    r10 = v5371;

    // 0x180b40b9a: shr r10, 0x20
    r10 = t147;

    // 0x180b40b9e: shr r10, cl
    r10 = t148;

    // 0x180b40ba1: xor r10, r9
    r10 = t149;

    // 0x180b40ba4: imul r10, r8
    r10 = t150;

    // 0x180b40ba8: xor r10, rsi
    r10 = t151;

    // 0x180b40bb5: xor rcx, r10
    rcx = t152;

    // 0x180b40bb8: or rcx, rdi
    rcx = t153;

    // 0x180b40bbb: not dl
    rdx = t154;

    // 0x180b40bbd: setne cl
    rcx = t155;

    // 0x180b40bc0: and cl, dl
    rcx = t156;

    // 0x180b40bc2: mov edx, eax
    rdx = t114;

    // 0x180b40bc4: xor dl, cl
    rdx = t157;

    // 0x180b40bc6: and dl, al
    rdx = t158;

    // 0x180b40bc8: mov rax, r11
    rax = v4936;

    // 0x180b40bd5: and rax, r8
    rax = t159;

    // 0x180b40bd8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3565;

    // 0x180b40bdf: lea rsi, [r11 + rdi]
    rsi = t160;

    // 0x180b40be3: and rsi, r8
    rsi = t161;

    // 0x180b40be6: xor dl, cl
    rdx = t162;

    // 0x180b40be8: movzx edx, dl
    rdx = t163;

    // 0x180b40beb: mov rcx, rdx
    rcx = v5492;

    // 0x180b40bee: mov r13, rdx
    r13 = v5492;

    // 0x180b40bf5: or rcx, qword ptr [rbp - 0x30]
    rcx = t164;

    // 0x180b40bfd: mov r8, qword ptr [rbp - 0x60]
    r8 = v4039;

    // 0x180b40c01: imul r8, rcx
    r8 = t165;

    // 0x180b40c05: mov rcx, rdi
    rcx = v5472;

    // 0x180b40c08: shr rcx, 0x29
    rcx = t166;

    // 0x180b40c0c: mov rdx, r11
    rdx = v4936;

    // 0x180b40c0f: shr rdx, 0x29
    rdx = t167;

    // 0x180b40c16: adc edx, ecx
    rdx = t168;

    // 0x180b40c18: shl rdx, 0x29
    rdx = t169;

    // 0x180b40c1c: or rdx, rsi
    rdx = t170;

    // 0x180b40c26: mov rax, rsi
    rax = v5582;

    // 0x180b40c29: sub rax, rdx
    rax = t171;

    // 0x180b40c2c: mov rcx, r14
    rcx = v4863;

    // 0x180b40c2f: mov r14, qword ptr [rbp - 0x38]
    r14 = v3989;

    // 0x180b40c36: add r14, rdx
    r14 = t172;

    // 0x180b40c39: mov rdi, r15
    rdi = v4922;

    // 0x180b40c43: imul rax, r15
    rax = t173;

    // 0x180b40c47: add r14, rax
    r14 = t174;

    // 0x180b40c4a: mov r15, r8
    r15 = v5529;

    // 0x180b40c4d: sub r14, r8
    r14 = t175;

    // 0x180b40c50: add r15, qword ptr [rbp - 0x40]
    r15 = t176;

    // 0x180b40c5e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x180b40c65: mov r8, rsi
    r8 = v5582;

    // 0x180b40c8d: mov rax, qword ptr [rbp - 0x18]
    rax = v4363;

    // 0x180b40c91: shr rax, cl
    rax = t177;

    // 0x180b40ca2: mov rsi, r11
    rsi = v4936;

    // 0x180b40ca5: xor rsi, rax
    rsi = t178;

    // 0x180b40ca8: imul rsi, rax
    rsi = t179;

    // 0x180b40cac: mov rcx, rsi
    rcx = v5754;

    // 0x180b40caf: shr rcx, 0x3c
    rcx = t180;

    // 0x180b40cb3: mov rdx, rsi
    rdx = v5754;

    // 0x180b40cb6: shr rdx, 0x20
    rdx = t181;

    // 0x180b40cba: shr rdx, cl
    rdx = t182;

    // 0x180b40cbd: imul r12, rdi
    r12 = t183;

    // 0x180b40cc1: add r12, r8
    r12 = t184;

    // 0x180b40cc4: xor rdx, rsi
    rdx = t185;

    // 0x180b40cc7: imul rdx, rax
    rdx = t186;

    // 0x180b40cd5: mov rdi, r11
    rdi = v4936;

    // 0x180b40cd8: xor rdi, rsi
    rdi = t187;

    // 0x180b40cdb: imul rdi, rsi
    rdi = t188;

    // 0x180b40cdf: mov rcx, rdi
    rcx = v5817;

    // 0x180b40ce2: shr rcx, 0x3c
    rcx = t189;

    // 0x180b40ce6: mov rax, rdi
    rax = v5817;

    // 0x180b40ce9: shr rax, 0x20
    rax = t190;

    // 0x180b40ced: shr rax, cl
    rax = t191;

    // 0x180b40cf0: xor rax, rdi
    rax = t192;

    // 0x180b40cf3: imul rax, rsi
    rax = t193;

    // 0x180b40cf7: xor rdx, rax
    rdx = t194;

    // 0x180b40d04: mov r8, r11
    r8 = v4936;

    // 0x180b40d07: xor r8, rdi
    r8 = t195;

    // 0x180b40d0a: imul r8, rdi
    r8 = t196;

    // 0x180b40d0e: mov rcx, r8
    rcx = v5875;

    // 0x180b40d11: shr rcx, 0x3c
    rcx = t197;

    // 0x180b40d15: mov rsi, r8
    rsi = v5875;

    // 0x180b40d18: shr rsi, 0x20
    rsi = t198;

    // 0x180b40d1c: shr rsi, cl
    rsi = t199;

    // 0x180b40d29: add r9, rdx
    r9 = t200;

    // 0x180b40d2c: xor rsi, r8
    rsi = t201;

    // 0x180b40d2f: imul rsi, rdi
    rsi = t202;

    // 0x180b40d33: xor rsi, rax
    rsi = t203;

    // 0x180b40d40: mov rdi, r11
    rdi = v4936;

    // 0x180b40d4a: xor rdi, rdx
    rdi = t204;

    // 0x180b40d4d: imul rdi, rdx
    rdi = t205;

    // 0x180b40d51: mov rcx, rdi
    rcx = v5954;

    // 0x180b40d54: shr rcx, 0x3c
    rcx = t206;

    // 0x180b40d58: mov r8, rdi
    r8 = v5954;

    // 0x180b40d5b: shr r8, 0x20
    r8 = t207;

    // 0x180b40d5f: shr r8, cl
    r8 = t208;

    // 0x180b40d6c: xor rcx, rsi
    rcx = t209;

    // 0x180b40d6f: xor r8, rdi
    r8 = t210;

    // 0x180b40d72: imul r8, rdx
    r8 = t211;

    // 0x180b40d76: xor r8, rax
    r8 = t212;

    // 0x180b40d83: xor rsi, r8
    rsi = t213;

    // 0x180b40d86: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3276;

    // 0x180b40d94: or rsi, rcx
    rsi = t214;

    // 0x180b40d97: sete dl
    rdx = t215;

    // 0x180b40da4: mov rdi, r11
    rdi = v4936;

    // 0x180b40da7: xor rdi, rsi
    rdi = t216;

    // 0x180b40daa: imul rdi, rsi
    rdi = t217;

    // 0x180b40dae: mov rcx, rdi
    rcx = v6056;

    // 0x180b40db1: shr rcx, 0x3c
    rcx = t218;

    // 0x180b40db5: mov r8, rdi
    r8 = v6056;

    // 0x180b40db8: shr r8, 0x20
    r8 = t219;

    // 0x180b40dbc: shr r8, cl
    r8 = t220;

    // 0x180b40dbf: xor r8, rdi
    r8 = t221;

    // 0x180b40dc2: imul r8, rsi
    r8 = t222;

    // 0x180b40dc6: xor r8, rax
    r8 = t223;

    // 0x180b40dd9: mov r8, qword ptr [r14 + r15]
    r8 = v4139;

    // 0x180b40ddd: sete r10b
    r10 = t224;

    // 0x180b40deb: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2895;

    // 0x180b40df2: xor rsi, rax
    rsi = v6124;

    // 0x180b40df9: mov rcx, rsi
    rcx = v6135;

    // 0x180b40e00: mov rdi, rsi
    rdi = v6135;

    // 0x180b40e0a: and r10d, edx
    r10 = t225;

    // 0x180b40e1c: imul r9, r10
    r9 = t226;

    // 0x180b40e2e: sub rax, r9
    rax = t227;

    // 0x180b40e31: imul rax, r13
    rax = t228;

    // 0x180b40e3c: lea r13, [r9 + rax]
    r13 = t229;

    // 0x180b40e40: sub rdi, r13
    rdi = t230;

    // 0x180b40e4d: add r9, rdi
    r9 = t231;

    // 0x180b40e5a: mov rax, r8
    rax = v6120;

    // 0x180b40e5d: mov rdi, r8
    rdi = v6120;

    // 0x180b40e60: xor rdi, rsi
    rdi = t232;

    // 0x180b40e63: imul rdi, rsi
    rdi = t233;

    // 0x180b40e67: mov rcx, rdi
    rcx = v6274;

    // 0x180b40e6a: shr rcx, 0x3c
    rcx = t234;

    // 0x180b40e6e: mov rdx, rdi
    rdx = v6274;

    // 0x180b40e71: shr rdx, 0x20
    rdx = t235;

    // 0x180b40e75: shr rdx, cl
    rdx = t236;

    // 0x180b40e82: mov r11, rax
    r11 = v6263;

    // 0x180b40e85: mov r10, rax
    r10 = v6263;

    // 0x180b40e88: xor r11, r8
    r11 = t237;

    // 0x180b40e8b: imul r11, r8
    r11 = t238;

    // 0x180b40e8f: mov rcx, r11
    rcx = v6316;

    // 0x180b40e92: shr rcx, 0x3c
    rcx = t239;

    // 0x180b40e96: mov rax, r11
    rax = v6316;

    // 0x180b40e99: shr rax, 0x20
    rax = t240;

    // 0x180b40e9d: shr rax, cl
    rax = t241;

    // 0x180b40ea0: xor rdx, rdi
    rdx = t242;

    // 0x180b40ea3: imul rdx, rsi
    rdx = t243;

    // 0x180b40ea7: xor rax, r11
    rax = t244;

    // 0x180b40eaa: imul rax, r8
    rax = t245;

    // 0x180b40eae: imul r9, qword ptr [rbp - 0x30]
    r9 = v6253;

    // 0x180b40eba: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x180b40ec4: add r13, r9
    r13 = t246;

    // 0x180b40ed1: sub r15, r13
    r15 = t247;

    // 0x180b40ed8: xor rdx, rax
    rdx = t248;

    // 0x180b40eea: sete sil
    rsi = t249;

    // 0x180b40ef8: mov rdi, r10
    rdi = v6307;

    // 0x180b40efb: xor rdi, rdx
    rdi = t250;

    // 0x180b40efe: imul rdi, rdx
    rdi = t251;

    // 0x180b40f02: mov rcx, rdi
    rcx = v6461;

    // 0x180b40f05: shr rcx, 0x3c
    rcx = t252;

    // 0x180b40f09: mov r11, rdi
    r11 = v6461;

    // 0x180b40f0c: shr r11, 0x20
    r11 = t253;

    // 0x180b40f10: shr r11, cl
    r11 = t254;

    // 0x180b40f13: xor r11, rdi
    r11 = t255;

    // 0x180b40f16: imul r11, rdx
    r11 = t256;

    // 0x180b40f1c: xor r11, rax
    r11 = t257;

    // 0x180b40f2e: sete dl
    rdx = t258;

    // 0x180b40f3b: mov r11, r10
    r11 = v6307;

    // 0x180b40f45: xor r11, rdi
    r11 = t259;

    // 0x180b40f48: imul r11, rdi
    r11 = t260;

    // 0x180b40f4c: mov rcx, r11
    rcx = v6556;

    // 0x180b40f4f: shr rcx, 0x3c
    rcx = t261;

    // 0x180b40f53: mov r14, r11
    r14 = v6556;

    // 0x180b40f56: shr r14, 0x20
    r14 = t262;

    // 0x180b40f5a: shr r14, cl
    r14 = t263;

    // 0x180b40f5d: xor r14, r11
    r14 = t264;

    // 0x180b40f60: imul r14, rdi
    r14 = t265;

    // 0x180b40f64: xor r14, rax
    r14 = t266;

    // 0x180b40f79: sete cl
    rcx = t267;

    // 0x180b40f7c: and ecx, edx
    rcx = t268;

    // 0x180b40f80: mov r8, rcx
    r8 = v6625;

    // 0x180b40f91: mov rsi, r10
    rsi = v6307;

    // 0x180b40f94: xor rsi, rdx
    rsi = t269;

    // 0x180b40f97: imul rsi, rdx
    rsi = t270;

    // 0x180b40f9b: mov rcx, rsi
    rcx = v6656;

    // 0x180b40f9e: shr rcx, 0x3c
    rcx = t271;

    // 0x180b40fa2: mov rdi, rsi
    rdi = v6656;

    // 0x180b40fa5: shr rdi, 0x20
    rdi = t272;

    // 0x180b40fa9: shr rdi, cl
    rdi = t273;

    // 0x180b40fac: xor rdi, rsi
    rdi = t274;

    // 0x180b40faf: imul rdi, rdx
    rdi = t275;

    // 0x180b40fb3: xor rdi, rax
    rdi = t276;

    // 0x180b40fbd: mov rax, rdi
    rax = v6696;

    // 0x180b40fc0: sub rax, r13
    rax = t277;

    // 0x180b40fc3: sub rax, r15
    rax = v6716;

    // 0x180b40fd0: add rbx, rax
    rbx = t278;

    // 0x180b40fe2: add rax, r13
    rax = v6402;

    // 0x180b40fef: sub r8, rax
    r8 = t279;

    // 0x180b40ffc: mov r10, qword ptr [rbp - 0x70]
    r10 = v3526;

    // 0x180b41000: mov rax, r10
    rax = v6779;

    // 0x180b41003: xor rax, r9
    rax = t280;

    // 0x180b41006: imul rax, r9
    rax = t281;

    // 0x180b4100a: mov rcx, rax
    rcx = v6790;

    // 0x180b4100d: shr rcx, 0x3c
    rcx = t282;

    // 0x180b41011: mov r11, rax
    r11 = v6790;

    // 0x180b41014: shr r11, 0x20
    r11 = t283;

    // 0x180b41018: shr r11, cl
    r11 = t284;

    // 0x180b41025: mov r14, r10
    r14 = v6779;

    // 0x180b41028: xor r14, rsi
    r14 = t285;

    // 0x180b4102b: imul r14, rsi
    r14 = t286;

    // 0x180b4102f: mov rcx, r14
    rcx = v6830;

    // 0x180b41032: shr rcx, 0x3c
    rcx = t287;

    // 0x180b41036: mov rdx, r14
    rdx = v6830;

    // 0x180b41039: shr rdx, 0x20
    rdx = t288;

    // 0x180b4103d: shr rdx, cl
    rdx = t289;

    // 0x180b41040: xor r11, rax
    r11 = t290;

    // 0x180b41043: imul r11, r9
    r11 = t291;

    // 0x180b41047: xor rdx, r14
    rdx = t292;

    // 0x180b4104a: imul rdx, rsi
    rdx = t293;

    // 0x180b4104e: mov rax, qword ptr [rbp - 0xf8]
    rax = v4922;

    // 0x180b41055: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3276;

    // 0x180b41059: and al, sil
    rax = t294;

    // 0x180b41067: xor r11, rdx
    r11 = t295;

    // 0x180b41079: sete al
    rax = t296;

    // 0x180b41086: mov r9, r10
    r9 = v6779;

    // 0x180b41089: xor r9, rdi
    r9 = t297;

    // 0x180b4108c: imul r9, rdi
    r9 = t298;

    // 0x180b41090: mov rcx, r9
    rcx = v6946;

    // 0x180b41093: shr rcx, 0x3c
    rcx = t299;

    // 0x180b41097: mov r11, r9
    r11 = v6946;

    // 0x180b4109a: shr r11, 0x20
    r11 = t300;

    // 0x180b4109e: shr r11, cl
    r11 = t301;

    // 0x180b410a1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5725;

    // 0x180b410b2: xor r11, r9
    r11 = t302;

    // 0x180b410b5: imul r11, rdi
    r11 = t303;

    // 0x180b410b9: xor r11, rdx
    r11 = t304;

    // 0x180b410cc: sete r12b
    r12 = t305;

    // 0x180b410d0: mov rsi, r10
    rsi = v6779;

    // 0x180b410dd: xor rsi, r11
    rsi = t306;

    // 0x180b410e0: imul rsi, r11
    rsi = t307;

    // 0x180b410e4: mov rcx, rsi
    rcx = v7045;

    // 0x180b410e7: shr rcx, 0x3c
    rcx = t308;

    // 0x180b410eb: mov r9, rsi
    r9 = v7045;

    // 0x180b410ee: shr r9, 0x20
    r9 = t309;

    // 0x180b410f2: shr r9, cl
    r9 = t310;

    // 0x180b410f5: xor r9, rsi
    r9 = t311;

    // 0x180b410f8: imul r9, r11
    r9 = t312;

    // 0x180b410fc: xor r9, rdx
    r9 = t313;

    // 0x180b41111: sete cl
    rcx = t314;

    // 0x180b41114: and ecx, r12d
    rcx = t315;

    // 0x180b41119: mov r11, rcx
    r11 = v7114;

    // 0x180b41126: xor r10, rax
    r10 = t316;

    // 0x180b41129: imul r10, rax
    r10 = t317;

    // 0x180b4112d: mov rcx, r10
    rcx = v7132;

    // 0x180b41130: shr rcx, 0x3c
    rcx = t318;

    // 0x180b41134: mov r9, r10
    r9 = v7132;

    // 0x180b41137: shr r9, 0x20
    r9 = t319;

    // 0x180b4113b: shr r9, cl
    r9 = t320;

    // 0x180b4113e: xor r9, r10
    r9 = t321;

    // 0x180b41141: imul r9, rax
    r9 = t322;

    // 0x180b41145: xor r9, rdx
    r9 = t323;

    // 0x180b4114c: mov rax, r9
    rax = v7172;

    // 0x180b4114f: sub rax, r13
    rax = t324;

    // 0x180b41152: sub rax, r15
    rax = v7192;

    // 0x180b41155: sub rax, rbx
    rax = v7200;

    // 0x180b41158: sub rax, r8
    rax = v7208;

    // 0x180b41165: add rcx, rax
    rcx = t325;

    // 0x180b41168: mov rax, qword ptr [rbp - 0x48]
    rax = v6201;

    // 0x180b4116c: add rax, qword ptr [rbp - 0xd8]
    rax = t326;

    // 0x180b41173: add rax, qword ptr [rbp - 0xf0]
    rax = t327;

    // 0x180b4117a: add rax, qword ptr [rbp - 0xe0]
    rax = t328;

    // 0x180b41181: add rax, qword ptr [rbp - 0xe8]
    rax = v7252;

    // 0x180b41188: add rax, r8
    rax = v7260;

    // 0x180b4118b: mov r9, r11
    r9 = v7121;

    // 0x180b4119c: add rax, rdx
    rax = t329;

    // 0x180b4119f: add rax, rcx
    rax = v7284;

    // 0x180b411a2: mov r11, rax
    r11 = v7292;

    // 0x180b411a9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3347;

    // 0x180b411ad: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3963;

    // 0x180b411b1: sub rsi, rdi
    rsi = v7313;

    // 0x180b411b4: mov r15, qword ptr [rbp - 0x38]
    r15 = v6165;

    // 0x180b411b8: mov rcx, r15
    rcx = v7325;

    // 0x180b411bb: imul rcx, rsi
    rcx = t330;

    // 0x180b411cd: sub rax, rcx
    rax = t331;

    // 0x180b411d0: mov r10, qword ptr [rbp - 0x58]
    r10 = v5492;

    // 0x180b411d4: imul rax, r10
    rax = t332;

    // 0x180b411d8: lea rdx, [rcx + rdi]
    rdx = v7329;

    // 0x180b411dc: add rcx, rax
    rcx = t333;

    // 0x180b411df: sub rsi, rcx
    rsi = t334;

    // 0x180b411e2: mov r8, qword ptr [rbp - 0x18]
    r8 = v4363;

    // 0x180b411e6: sub r8, rcx
    r8 = t335;

    // 0x180b411e9: sub r8, rdi
    r8 = v7373;

    // 0x180b411ec: add rax, rdx
    rax = t336;

    // 0x180b411ef: mov rcx, rsi
    rcx = v7363;

    // 0x180b411f2: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7397;

    // 0x180b411f7: sub r8, rcx
    r8 = t337;

    // 0x180b411fa: add rax, rcx
    rax = t338;

    // 0x180b411fd: mov r12, qword ptr [rbp - 8]
    r12 = v6892;

    // 0x180b41201: mov rcx, r12
    rcx = v7419;

    // 0x180b41204: or rcx, r9
    rcx = v7276;

    // 0x180b4120b: mov r13, r9
    r13 = v7276;

    // 0x180b41212: mov r14, qword ptr [rbp - 0x40]
    r14 = v6625;

    // 0x180b41216: or rcx, r14
    rcx = v7454;

    // 0x180b4121d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6384;

    // 0x180b41221: or rcx, rbx
    rcx = v7474;

    // 0x180b4122c: add rax, r8
    rax = v7411;

    // 0x180b4122f: mov r9, qword ptr [rbp - 0x68]
    r9 = v2673;

    // 0x180b41240: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2895;

    // 0x180b41247: mov r8, rdx
    r8 = v7521;

    // 0x180b4124a: xor r8, rdi
    r8 = v7519;

    // 0x180b41251: mov rcx, r8
    rcx = v7532;

    // 0x180b41258: mov rsi, r8
    rsi = v7532;

    // 0x180b41277: mov r8, rdx
    r8 = v7521;

    // 0x180b4127a: xor r8, rdi
    r8 = v7583;

    // 0x180b41281: mov rcx, r8
    rcx = v7594;

    // 0x180b41288: mov r11, r8
    r11 = v7594;

    // 0x180b412b6: mov ecx, dword ptr [rbp - 0xa0]
    rcx = t339;

    // 0x180b412bc: mov rdi, rsi
    rdi = v7652;

    // 0x180b412bf: lea r8, [rsi + rcx]
    r8 = t340;

    // 0x180b412c3: or rsi, rcx
    rsi = t341;

    // 0x180b412c6: mov rcx, r8
    rcx = v7665;

    // 0x180b412c9: sub r8, rsi
    r8 = t342;

    // 0x180b412d9: and rcx, rdx
    rcx = t343;

    // 0x180b412e1: seta sil
    rsi = t344;

    // 0x180b412e5: and r8, rdx
    r8 = t345;

    // 0x180b412eb: sbb esi, 0
    rsi = t346;

    // 0x180b412ee: shl rsi, 0x25
    rsi = t347;

    // 0x180b412f2: or rsi, r8
    rsi = t348;

    // 0x180b412f5: mov rax, qword ptr [rbp - 0x138]
    rax = v3071;

    // 0x180b412fc: or rax, qword ptr [rbp - 0x128]
    rax = v3188;

    // 0x180b41303: mov r8, qword ptr [rbp - 0x98]
    r8 = v2971;

    // 0x180b4130a: or r8, rax
    r8 = v7757;

    // 0x180b4130d: mov rcx, r14
    rcx = v7454;

    // 0x180b41310: or rcx, rbx
    rcx = v7474;

    // 0x180b41313: or r8, rcx
    r8 = v7775;

    // 0x180b4131d: mov rax, qword ptr [rbp - 0x118]
    rax = v3435;

    // 0x180b41324: sub rax, rsi
    rax = t349;

    // 0x180b41327: mov rdi, rax
    rdi = v7802;

    // 0x180b4132e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3578;

    // 0x180b41335: sub r8, rsi
    r8 = t350;

    // 0x180b41338: add rsi, rdi
    rsi = v7748;

    // 0x180b4133b: sub r8, rdi
    r8 = v7818;

    // 0x180b4133e: sub rax, rdi
    rax = v7802;

    // 0x180b41345: add rsi, r8
    rsi = v7826;

    // 0x180b41348: sub rax, r8
    rax = v7842;

    // 0x180b4134f: add rax, rsi
    rax = v7854;

    // 0x180b41370: mov r9, rsi
    r9 = v7904;

    // 0x180b41373: mov r13, qword ptr [rbp - 0x120]
    r13 = v3539;

    // 0x180b41384: mov r8, rdi
    r8 = v7931;

    // 0x180b4138a: mov rbx, r13
    rbx = v7914;

    // 0x180b41391: mov r14, rsi
    r14 = v7904;

    // 0x180b41394: mov r9, rsi
    r9 = v7904;

    // 0x180b4139d: mov rax, qword ptr [rbp - 0x130]
    rax = v3461;

    // 0x180b413a4: mov r12, qword ptr [rbp - 0x100]
    r12 = v6307;

    // 0x180b413ab: sub rax, r12
    rax = t351;

    // 0x180b413ae: mov rsi, r10
    rsi = v7347;

    // 0x180b413b1: or rsi, r15
    rsi = t352;

    // 0x180b413b4: mov r10, rsi
    r10 = v7984;

    // 0x180b413b7: imul r10, rax
    r10 = t353;

    // 0x180b413c1: mov r15, r13
    r15 = v7914;

    // 0x180b413df: mov rdx, r12
    rdx = v7972;

    // 0x180b413e2: add rdx, r10
    rdx = t354;

    // 0x180b413e5: sub rdi, rdx
    rdi = t355;

    // 0x180b413e8: add rdi, r9
    rdi = t356;

    // 0x180b413eb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4054;

    // 0x180b413ef: imul rdi, rbx
    rdi = v8091;

    // 0x180b413f3: add r10, rdi
    r10 = t357;

    // 0x180b413f6: sub rax, r10
    rax = t358;

    // 0x180b413f9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3552;

    // 0x180b41400: sub r8, rdx
    r8 = t359;

    // 0x180b41403: sub r8, rdi
    r8 = t360;

    // 0x180b41406: add rdi, rdx
    rdi = t361;

    // 0x180b41409: mov r9, rax
    r9 = v8113;

    // 0x180b41410: sub r8, r9
    r8 = v8131;

    // 0x180b41413: sub rax, r9
    rax = v8113;

    // 0x180b41416: add rdi, r9
    rdi = v8139;

    // 0x180b4141e: sub rax, r8
    rax = v8161;

    // 0x180b41421: add rdi, r8
    rdi = v8169;

    // 0x180b41424: mov r15, qword ptr [rbp - 0x20]
    r15 = v7276;

    // 0x180b4142c: add rdi, rax
    rdi = v8189;

    // 0x180b4142f: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x180b41441: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x180b41458: mov r14, qword ptr [rbp - 0x140]
    r14 = v3474;

    // 0x180b4145f: sub r14, r8
    r14 = t362;

    // 0x180b41462: imul rsi, r14
    rsi = t363;

    // 0x180b41473: add r8, rsi
    r8 = t364;

    // 0x180b41476: sub rdi, r8
    rdi = t365;

    // 0x180b41483: add r9, rdi
    r9 = t366;

    // 0x180b41486: imul r9, rbx
    r9 = v8293;

    // 0x180b4148a: add rsi, r9
    rsi = t367;

    // 0x180b4148d: sub r14, rsi
    r14 = t368;

    // 0x180b4149a: mov rsi, rax
    rsi = v8226;

    // 0x180b414aa: or rax, qword ptr [rbp - 0x170]
    rax = v3246;

    // 0x180b414b1: or rax, qword ptr [rbp - 0x78]
    rax = v8345;

    // 0x180b414b5: or rax, qword ptr [rbp - 0x40]
    rax = v8352;

    // 0x180b414c7: imul rdx, rax
    rdx = v8377;

    // 0x180b414d8: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3487;

    // 0x180b414df: imul r10, rdx
    r10 = v8393;

    // 0x180b414e3: sub rdx, r8
    rdx = t369;

    // 0x180b414e6: sub rdx, r9
    rdx = t370;

    // 0x180b414e9: add r9, r8
    r9 = t371;

    // 0x180b414ec: mov r8, r14
    r8 = v8313;

    // 0x180b414f3: sub rdx, rcx
    rdx = v8407;

    // 0x180b414f6: sub r8, rcx
    r8 = v8423;

    // 0x180b414f9: add r9, rcx
    r9 = v8415;

    // 0x180b414fc: mov rbx, qword ptr [rbp - 8]
    rbx = v6892;

    // 0x180b41504: sub r8, rdx
    r8 = v8437;

    // 0x180b41507: add r9, rdx
    r9 = v8445;

    // 0x180b4150a: mov rsi, r15
    rsi = v8197;

    // 0x180b41511: add r9, r8
    r9 = v8467;

    // 0x180b4151c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3500;

    // 0x180b41523: mov rdx, r8
    rdx = v8504;

    // 0x180b41529: shr rdx, cl
    rdx = t372;

    // 0x180b4152c: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x180b4153e: mov rax, rdx
    rax = v8510;

    // 0x180b41541: sub rax, r8
    rax = t373;

    // 0x180b41544: mov r14, qword ptr [rbp - 0x30]
    r14 = v4054;

    // 0x180b41548: imul rax, r14
    rax = v8543;

    // 0x180b41556: imul rcx, r8
    rcx = t374;

    // 0x180b4155a: sub rcx, rax
    rcx = t375;

    // 0x180b41562: add rax, r8
    rax = t376;

    // 0x180b41565: mov r10, r8
    r10 = v8504;

    // 0x180b41568: add rcx, rax
    rcx = v8575;

    // 0x180b41572: mov r8, qword ptr [rbp - 0x168]
    r8 = v3513;

    // 0x180b41579: sub r8, rdx
    r8 = t377;

    // 0x180b4157c: sub r13, rdx
    r13 = t378;

    // 0x180b4157f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7782;

    // 0x180b4158a: lea rax, [rcx + rdx]
    rax = v8510;

    // 0x180b4158e: sub r13, rcx
    r13 = v8614;

    // 0x180b41591: sub r8, rcx
    r8 = v8606;

    // 0x180b41598: add rax, r13
    rax = v8628;

    // 0x180b4159b: sub r8, r13
    r8 = v8638;

    // 0x180b415a2: add r8, rax
    r8 = v8650;

    // 0x180b415ac: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3855;

    // 0x180b415d4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3552;

    // 0x180b415db: imul rax, rcx
    rax = t379;

    // 0x180b415df: sub rcx, rbx
    rcx = t380;

    // 0x180b415e2: mov rdx, rcx
    rdx = v8730;

    // 0x180b415e5: mov r12, qword ptr [rbp - 0x38]
    r12 = v6165;

    // 0x180b415e9: imul rdx, r12
    rdx = t381;

    // 0x180b415fb: sub r8, rdx
    r8 = t382;

    // 0x180b415fe: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5492;

    // 0x180b41602: imul r8, rsi
    r8 = t383;

    // 0x180b41606: lea r9, [rdx + rbx]
    r9 = t384;

    // 0x180b4160a: add rdx, r8
    rdx = t385;

    // 0x180b4160d: sub rcx, rdx
    rcx = t386;

    // 0x180b41610: sub rax, rdx
    rax = t387;

    // 0x180b41613: sub rax, rbx
    rax = t388;

    // 0x180b41616: mov rdx, rcx
    rdx = v8776;

    // 0x180b41619: imul rdx, r14
    rdx = v8800;

    // 0x180b4161d: sub rax, rdx
    rax = t389;

    // 0x180b41620: mov r13, qword ptr [rbp - 0x10]
    r13 = v6384;

    // 0x180b41628: sub rcx, rdx
    rcx = t390;

    // 0x180b4162b: sub rcx, rax
    rcx = v8820;

    // 0x180b41633: add r8, r9
    r8 = t391;

    // 0x180b41636: add r8, rdx
    r8 = t392;

    // 0x180b41639: add r8, rax
    r8 = v8848;

    // 0x180b4163c: add r8, rcx
    r8 = v8856;

    // 0x180b41650: imul rax, r10
    rax = t393;

    // 0x180b4165e: imul rdx, r12
    rdx = t394;

    // 0x180b4166c: add rcx, rdx
    rcx = t395;

    // 0x180b4166f: mov r8, rsi
    r8 = v8760;

    // 0x180b41672: imul rcx, rsi
    rcx = t396;

    // 0x180b41676: mov ebx, r8d
    rbx = t163;

    // 0x180b41679: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3565;

    // 0x180b41680: sub r10, rdi
    r10 = t397;

    // 0x180b4168d: add r10, r8
    r10 = t398;

    // 0x180b41690: not bl
    rbx = t399;

    // 0x180b41692: movzx r9d, bl
    r9 = t400;

    // 0x180b41696: and r9d, r12d
    r9 = t401;

    // 0x180b41699: or r9d, r14d
    r9 = t402;

    // 0x180b4169c: imul r9, r10
    r9 = t403;

    // 0x180b416a0: add rdi, r9
    rdi = t404;

    // 0x180b416a3: sub rax, rdi
    rax = t405;

    // 0x180b416a6: add rax, r8
    rax = t406;

    // 0x180b416a9: mov r15, r13
    r15 = v8814;

    // 0x180b416b0: mov rbx, qword ptr [rbp - 0x160]
    rbx = v4337;

    // 0x180b416b7: sub rbx, rdi
    rbx = t407;

    // 0x180b416ba: sub rbx, rax
    rbx = v8991;

    // 0x180b416bd: add rbx, r8
    rbx = t408;

    // 0x180b416c0: sub r10, rax
    r10 = v8925;

    // 0x180b416c3: sub r10, r9
    r10 = t409;

    // 0x180b416c6: add rax, rdi
    rax = v8959;

    // 0x180b416c9: mov rdi, rbx
    rdi = v9007;

    // 0x180b416cc: mov r14, qword ptr [rbp - 0x40]
    r14 = v6625;

    // 0x180b416d4: sub r10, rdi
    r10 = v9023;

    // 0x180b416d7: sub rbx, rdi
    rbx = v9007;

    // 0x180b416da: add rax, rdi
    rax = v9031;

    // 0x180b416dd: mov r11, qword ptr [rbp - 8]
    r11 = v6892;

    // 0x180b416e5: sub rbx, r10
    rbx = v9055;

    // 0x180b416e8: add rax, r10
    rax = v9063;

    // 0x180b416f5: add rdi, rax
    rdi = t410;

    // 0x180b416f8: mov r13, qword ptr [rbp - 0x20]
    r13 = v7276;

    // 0x180b41700: add rdi, rbx
    rdi = v9095;

    // 0x180b41703: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2673;

    // 0x180b4170e: mov r8, qword ptr [rbp - 0x90]
    r8 = v2895;

    // 0x180b41715: mov rax, qword ptr [rbp - 0x88]
    rax = v5143;

    // 0x180b4171c: sub r8, rax
    r8 = t411;

    // 0x180b4171f: mov r9, qword ptr [rbp - 0x80]
    r9 = v5509;

    // 0x180b41723: or r9, r12
    r9 = t412;

    // 0x180b41726: imul r9, r8
    r9 = t413;

    // 0x180b4172a: add rax, r9
    rax = t414;

    // 0x180b4172d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4936;

    // 0x180b41734: sub rdi, rax
    rdi = t415;

    // 0x180b4173b: add r9, rdi
    r9 = v9151;

    // 0x180b4173e: sub r8, r9
    r8 = t416;

    // 0x180b41741: mov r9, qword ptr [rbp - 0x60]
    r9 = v5725;

    // 0x180b41745: sub r9, rax
    r9 = t417;

    // 0x180b41748: add rax, rdi
    rax = v9155;

    // 0x180b4174b: sub r9, rdi
    r9 = v9195;

    // 0x180b4174e: mov rdi, r8
    rdi = v9185;

    // 0x180b41755: add rax, rdi
    rax = v9203;

    // 0x180b41758: sub r9, rdi
    r9 = v9211;

    // 0x180b4175b: sub r8, rdi
    r8 = v9185;

    // 0x180b41762: add rax, r9
    rax = v9225;

    // 0x180b41765: sub r8, r9
    r8 = v9241;

    // 0x180b4176c: add r8, rax
    r8 = v9253;

    // 0x180b4176f: mov rdi, rsi
    rdi = v9117;

    // 0x180b41783: imul rax, qword ptr [rbp - 0x28]
    rax = v9294;

    // 0x180b41795: imul rsi, qword ptr [rbp - 0xd0]
    rsi = v3578;

    // 0x180b417a4: mov r12, rdi
    r12 = v9281;

    // 0x180b417bf: add rsi, rax
    rsi = v9333;

    // 0x180b417c2: add rsi, qword ptr [rbp - 0x108]
    rsi = t418;

    // 0x180b417c9: add rax, qword ptr [rbp - 0x70]
    rax = v7172;

    // 0x180b417d1: sub rax, rsi
    rax = v9351;

    // 0x180b417de: add rdi, rax
    rdi = t419;

    // 0x180b417ef: add rax, qword ptr [rbp - 0xd8]
    rax = v3422;

    // 0x180b417f6: add rax, rsi
    rax = v9387;

    // 0x180b4180a: add rsi, rdi
    rsi = v9405;

    // 0x180b4181f: imul rax, qword ptr [rbp - 0x38]
    rax = t420;

    // 0x180b41824: add rax, qword ptr [rbp - 0x178]
    rax = t421;

    // 0x180b4182b: sub rdx, rcx
    rdx = t422;

    // 0x180b41838: add rsi, rdx
    rsi = t423;

    // 0x180b4183b: imul rsi, qword ptr [rbp - 0x30]
    rsi = v9460;

    // 0x180b41840: sub rdx, rsi
    rdx = t424;

    // 0x180b4184d: add rdi, rdx
    rdi = t425;

    // 0x180b41854: sub rdx, rdi
    rdx = v9472;

    // 0x180b41861: add r8, rdx
    r8 = t426;

    // 0x180b41868: sub rdx, r8
    rdx = v9494;

    // 0x180b41875: add r9, rdx
    r9 = t427;

    // 0x180b4187c: sub rdx, r9
    rdx = v9516;

    // 0x180b41889: add rdx, r10
    rdx = t428;

    // 0x180b4188c: add rdx, 0x2054f
    rdx = t429;

    // 0x180b41897: add rcx, rax
    rcx = t430;

    // 0x180b4189a: add rcx, rsi
    rcx = t431;

    // 0x180b4189d: add rcx, rdi
    rcx = v9576;

    // 0x180b418a0: add rcx, r8
    rcx = v9584;

    // 0x180b418a3: add rcx, r9
    rcx = v9592;

    // 0x180b418a6: add rcx, rdx
    rcx = v9600;

    // 0x180b418b3: add rax, rcx
    rax = t432;

    // 0x180b418b6: add rax, qword ptr [rbp - 0x48]
    rax = t433;

    // 0x180b418c1: pop rbp
    rbp = v2057;

    // 0x1803b50cc: mov rsp, r12
    rsp = v9325;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7498;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7874;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8203;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8481;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8395;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8585;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8670;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8864;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9109;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9273;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9310;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v9688;

    // 0x180185f4a: mov rdi, rcx
    rdi = v9674;

    // 0x180185f57: mov r15, rcx
    r15 = v9674;

    // 0x180185f5a: imul r15, r14
    r15 = t434;

    // 0x180185f5e: mov r13, r15
    r13 = v9838;

    // 0x180185f61: shr r13, 0x20
    r13 = t435;

    // 0x180185f65: mov rbx, r15
    rbx = v9838;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t436;

    // 0x180185f6c: mov r12, r13
    r12 = v9844;

    // 0x180185f6f: mov ecx, ebx
    rcx = t437;

    // 0x180185f71: shr r12, cl
    r12 = t438;

    // 0x180185f74: xor r12, r15
    r12 = t439;

    // 0x180185f77: imul r12, r14
    r12 = t440;

    // 0x180185f7b: xor r12, rdi
    r12 = t441;

    // 0x180185f7e: shl rsi, 9
    rsi = t442;

    // 0x180185f82: or rsi, r8
    rsi = t443;

    // 0x180185f97: mov ecx, ebx
    rcx = t444;

    // 0x180185f99: shr r13, cl
    r13 = t445;

    // 0x180185f9c: xor r15, r13
    r15 = t446;

    // 0x180185f9f: imul r15, r14
    r15 = t447;

    // 0x180185fa3: xor r15, rdi
    r15 = t448;

    // 0x180185fb0: imul rax, r12
    rax = t449;

    // 0x180185fbb: neg rax
    rax = t450;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t451;

    // 0x180185fd7: neg rax
    rax = t452;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t453;

    // 0x180185ff3: neg rax
    rax = t454;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t455;

    // 0x18018600f: neg rax
    rax = t456;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t457;

    // 0x18018602e: xor r8, rdi
    r8 = t458;

    // 0x180186031: xor r8, rax
    r8 = t459;

    // 0x18018603e: imul rax, r12
    rax = t460;

    // 0x180186049: sub r9, rax
    r9 = t461;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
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
    *(uint8_t*)0x7fff001fee7f = t469;
    *(uint8_t*)0x7fff001fee7e = t470;
    *(uint8_t*)0x7fff001fee7d = t471;
    *(uint8_t*)0x7fff001fee7c = t472;
    *(uint8_t*)0x7fff001fee7b = t473;
    *(uint8_t*)0x7fff001fee7a = t474;
    *(uint8_t*)0x7fff001fee79 = t475;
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
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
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
    *(uint8_t*)0x7fff001feebf = t483;
    *(uint8_t*)0x7fff001feebe = t484;
    *(uint8_t*)0x7fff001feebd = t485;
    *(uint8_t*)0x7fff001feebc = t486;
    *(uint8_t*)0x7fff001feebb = t487;
    *(uint8_t*)0x7fff001feeba = t488;
    *(uint8_t*)0x7fff001feeb9 = t489;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t490;
    *(uint8_t*)0x7fff001feec6 = t491;
    *(uint8_t*)0x7fff001feec5 = t492;
    *(uint8_t*)0x7fff001feec4 = t493;
    *(uint8_t*)0x7fff001feec3 = t494;
    *(uint8_t*)0x7fff001feec2 = t495;
    *(uint8_t*)0x7fff001feec1 = t496;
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
    *(uint8_t*)0x7fff001feee7 = t497;
    *(uint8_t*)0x7fff001feee6 = t498;
    *(uint8_t*)0x7fff001feee5 = t499;
    *(uint8_t*)0x7fff001feee4 = t500;
    *(uint8_t*)0x7fff001feee3 = t501;
    *(uint8_t*)0x7fff001feee2 = t502;
    *(uint8_t*)0x7fff001feee1 = t503;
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
    *(uint8_t*)0x7fff001feeff = t504;
    *(uint8_t*)0x7fff001feefe = t505;
    *(uint8_t*)0x7fff001feefd = t506;
    *(uint8_t*)0x7fff001feefc = t507;
    *(uint8_t*)0x7fff001feefb = t508;
    *(uint8_t*)0x7fff001feefa = t509;
    *(uint8_t*)0x7fff001feef9 = t510;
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
    *(uint8_t*)0x7fff001fef0f = t511;
    *(uint8_t*)0x7fff001fef0e = t512;
    *(uint8_t*)0x7fff001fef0d = t513;
    *(uint8_t*)0x7fff001fef0c = t514;
    *(uint8_t*)0x7fff001fef0b = t515;
    *(uint8_t*)0x7fff001fef0a = t516;
    *(uint8_t*)0x7fff001fef09 = t517;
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
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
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
    *(uint8_t*)0x7fff001fef7f = t532;
    *(uint8_t*)0x7fff001fef7e = t533;
    *(uint8_t*)0x7fff001fef7d = t534;
    *(uint8_t*)0x7fff001fef7c = t535;
    *(uint8_t*)0x7fff001fef7b = t536;
    *(uint8_t*)0x7fff001fef7a = t537;
    *(uint8_t*)0x7fff001fef79 = t538;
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
    *(uint8_t*)0x7fff001fefbf = t539;
    *(uint8_t*)0x7fff001fefbe = t540;
    *(uint8_t*)0x7fff001fefbd = t541;
    *(uint8_t*)0x7fff001fefbc = t542;
    *(uint8_t*)0x7fff001fefbb = t543;
    *(uint8_t*)0x7fff001fefba = t544;
    *(uint8_t*)0x7fff001fefb9 = t545;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039d257: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801435fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18014360f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b40389: push rbp
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b403c6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2809;

    // 0x180b4044d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2971;

    // 0x180b40486: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2933;

    // 0x180b4049d: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3071;

    // 0x180b404bd: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x180b404f3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b404fa: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3188;

    // 0x180b40523: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x180b40527: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdc9890ed8659dd3f;

    // 0x180b4052e: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3246;

    // 0x180b40541: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdc9890ed8659dd40;

    // 0x180b40555: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x180b40574: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t546;
    *(uint8_t*)0x7fff001fede6 = t547;
    *(uint8_t*)0x7fff001fede5 = t548;
    *(uint8_t*)0x7fff001fede4 = t549;
    *(uint8_t*)0x7fff001fede3 = t550;
    *(uint8_t*)0x7fff001fede2 = t551;
    *(uint8_t*)0x7fff001fede1 = t552;
    *(uint64_t*)0x7fff001fede0 = v3347;

    // 0x180b40588: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t553;
    *(uint8_t*)0x7fff001fee26 = t554;
    *(uint8_t*)0x7fff001fee25 = t555;
    *(uint8_t*)0x7fff001fee24 = t556;
    *(uint8_t*)0x7fff001fee23 = t557;
    *(uint8_t*)0x7fff001fee22 = t558;
    *(uint8_t*)0x7fff001fee21 = t559;
    *(uint64_t*)0x7fff001fee20 = v3364;

    // 0x180b4059f: cmp r9, rsi
    *(bytes<0>*)<sym> = t560;

    // 0x180b405a2: mov esi, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x180b405a4: adc esi, 0
    *(bytes<0>*)<sym> = t562;

    // 0x180b405ab: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xe0;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0x51;
    *(uint8_t*)0x7fff001fed5c = 0xd2;
    *(uint8_t*)0x7fff001fed5b = 0xa5;
    *(uint8_t*)0x7fff001fed5a = 0x8e;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v3422;

    // 0x180b405b7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t563;
    *(uint8_t*)0x7fff001fed1e = t564;
    *(uint8_t*)0x7fff001fed1d = t565;
    *(uint8_t*)0x7fff001fed1c = t566;
    *(uint8_t*)0x7fff001fed1b = t567;
    *(uint8_t*)0x7fff001fed1a = t568;
    *(uint8_t*)0x7fff001fed19 = t569;
    *(uint64_t*)0x7fff001fed18 = v3435;

    // 0x180b405c3: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v3448;

    // 0x180b405cf: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t570;
    *(uint8_t*)0x7fff001fed06 = t571;
    *(uint8_t*)0x7fff001fed05 = t572;
    *(uint8_t*)0x7fff001fed04 = t573;
    *(uint8_t*)0x7fff001fed03 = t574;
    *(uint8_t*)0x7fff001fed02 = t575;
    *(uint8_t*)0x7fff001fed01 = t576;
    *(uint64_t*)0x7fff001fed00 = v3461;

    // 0x180b405de: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t577;
    *(uint8_t*)0x7fff001fecf6 = t578;
    *(uint8_t*)0x7fff001fecf5 = t579;
    *(uint8_t*)0x7fff001fecf4 = t580;
    *(uint8_t*)0x7fff001fecf3 = t581;
    *(uint8_t*)0x7fff001fecf2 = t582;
    *(uint8_t*)0x7fff001fecf1 = t583;
    *(uint64_t*)0x7fff001fecf0 = v3474;

    // 0x180b405ed: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t584;
    *(uint8_t*)0x7fff001fecde = t585;
    *(uint8_t*)0x7fff001fecdd = t586;
    *(uint8_t*)0x7fff001fecdc = t587;
    *(uint8_t*)0x7fff001fecdb = t588;
    *(uint8_t*)0x7fff001fecda = t589;
    *(uint8_t*)0x7fff001fecd9 = t590;
    *(uint64_t*)0x7fff001fecd8 = v3487;

    // 0x180b405fc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t591;
    *(uint8_t*)0x7fff001fed96 = t592;
    *(uint8_t*)0x7fff001fed95 = t593;
    *(uint8_t*)0x7fff001fed94 = t594;
    *(uint8_t*)0x7fff001fed93 = t595;
    *(uint8_t*)0x7fff001fed92 = t596;
    *(uint8_t*)0x7fff001fed91 = t597;
    *(uint64_t*)0x7fff001fed90 = v3500;

    // 0x180b4060b: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t598;
    *(uint8_t*)0x7fff001fecce = t599;
    *(uint8_t*)0x7fff001feccd = t600;
    *(uint8_t*)0x7fff001feccc = t601;
    *(uint8_t*)0x7fff001feccb = t602;
    *(uint8_t*)0x7fff001fecca = t603;
    *(uint8_t*)0x7fff001fecc9 = t604;
    *(uint64_t*)0x7fff001fecc8 = v3513;

    // 0x180b4061a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t605;
    *(uint8_t*)0x7fff001fedc6 = t606;
    *(uint8_t*)0x7fff001fedc5 = t607;
    *(uint8_t*)0x7fff001fedc4 = t608;
    *(uint8_t*)0x7fff001fedc3 = t609;
    *(uint8_t*)0x7fff001fedc2 = t610;
    *(uint8_t*)0x7fff001fedc1 = t611;
    *(uint64_t*)0x7fff001fedc0 = v3526;

    // 0x180b40626: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3539;

    // 0x180b40635: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t612;
    *(uint8_t*)0x7fff001fed6e = t613;
    *(uint8_t*)0x7fff001fed6d = t614;
    *(uint8_t*)0x7fff001fed6c = t615;
    *(uint8_t*)0x7fff001fed6b = t616;
    *(uint8_t*)0x7fff001fed6a = t617;
    *(uint8_t*)0x7fff001fed69 = t618;
    *(uint64_t*)0x7fff001fed68 = v3552;

    // 0x180b40644: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t619;
    *(uint8_t*)0x7fff001fed76 = t620;
    *(uint8_t*)0x7fff001fed75 = t621;
    *(uint8_t*)0x7fff001fed74 = t622;
    *(uint8_t*)0x7fff001fed73 = t623;
    *(uint8_t*)0x7fff001fed72 = t624;
    *(uint8_t*)0x7fff001fed71 = t625;
    *(uint64_t*)0x7fff001fed70 = v3565;

    // 0x180b40653: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t626;
    *(uint8_t*)0x7fff001fed66 = t627;
    *(uint8_t*)0x7fff001fed65 = t628;
    *(uint8_t*)0x7fff001fed64 = t629;
    *(uint8_t*)0x7fff001fed63 = t630;
    *(uint8_t*)0x7fff001fed62 = t631;
    *(uint8_t*)0x7fff001fed61 = t632;
    *(uint64_t*)0x7fff001fed60 = v3578;

    // 0x180b40664: mov qword ptr [r10 + rdx], r14
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x180b406d7: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b406ea: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b406f4: mov dword ptr [rbp - 0xb4], r10d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180b40713: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x2;
    *(uint8_t*)0x7fff001fece3 = 0xd8;
    *(uint8_t*)0x7fff001fece2 = 0x98;
    *(uint8_t*)0x7fff001fece1 = 0xd5;
    *(uint64_t*)0x7fff001fece0 = v3825;

    // 0x180b40724: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfffffff81cf24942;

    // 0x180b4072e: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3855;

    // 0x180b40738: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xffffffeabba68c1e;

    // 0x180b4076d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3963;

    // 0x180b407a0: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4007;

    // 0x180b407a4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3989;

    // 0x180b407b0: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4039;

    // 0x180b407c8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3276;

    // 0x180b407e0: cmp rdx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t633;

    // 0x180b407e4: mov r8d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x180b407e7: adc r8d, 0
    *(bytes<0>*)<sym> = t634;

    // 0x180b407fe: cmp rdx, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x180b40801: adc ebx, 0
    *(bytes<0>*)<sym> = t636;

    // 0x180b40818: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4190;

    // 0x180b4082c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4218;

    // 0x180b40836: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t637;
    *(uint8_t*)0x7fff001fedb6 = t638;
    *(uint8_t*)0x7fff001fedb5 = t639;
    *(uint8_t*)0x7fff001fedb4 = t640;
    *(uint8_t*)0x7fff001fedb3 = t641;
    *(uint8_t*)0x7fff001fedb2 = t642;
    *(uint8_t*)0x7fff001fedb1 = t643;
    *(uint64_t*)0x7fff001fedb0 = v4181;

    // 0x180b40840: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4054;

    // 0x180b40860: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t644;
    *(uint8_t*)0x7fff001fedae = t645;
    *(uint8_t*)0x7fff001fedad = t646;
    *(uint8_t*)0x7fff001fedac = t647;
    *(uint8_t*)0x7fff001fedab = t648;
    *(uint8_t*)0x7fff001fedaa = t649;
    *(uint8_t*)0x7fff001feda9 = t650;
    *(uint64_t*)0x7fff001feda8 = v4307;

    // 0x180b408b8: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t651;
    *(uint8_t*)0x7fff001fecd6 = t652;
    *(uint8_t*)0x7fff001fecd5 = t653;
    *(uint8_t*)0x7fff001fecd4 = t654;
    *(uint8_t*)0x7fff001fecd3 = t655;
    *(uint8_t*)0x7fff001fecd2 = t656;
    *(uint8_t*)0x7fff001fecd1 = t657;
    *(uint64_t*)0x7fff001fecd0 = v4337;

    // 0x180b408c2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v4363;

    // 0x180b408c6: cmp r9, 1
    *(bytes<0>*)<sym> = t665;

    // 0x180b408ca: adc esi, -1
    *(bytes<0>*)<sym> = t666;

    // 0x180b408cd: sub esi, edx
    *(bytes<0>*)<sym> = t667;

    // 0x180b408d2: cmp rax, r9
    *(bytes<0>*)<sym> = t668;

    // 0x180b408d5: adc esi, 0
    *(bytes<0>*)<sym> = t669;

    // 0x180b408d8: mov qword ptr [r11 + r14], r8
    *(uint8_t*)0x7fff001fed8f = t670;
    *(uint8_t*)0x7fff001fed8e = t671;
    *(uint8_t*)0x7fff001fed8d = t672;
    *(uint8_t*)0x7fff001fed8c = t673;
    *(uint8_t*)0x7fff001fed8b = t674;
    *(uint8_t*)0x7fff001fed8a = t675;
    *(uint8_t*)0x7fff001fed89 = t676;
    *(uint64_t*)0x7fff001fed88 = v4139;

    // 0x180b408de: shr ecx, 0x16
    *(bytes<0>*)<sym> = t677;

    // 0x180b408e1: and ecx, 1
    *(bytes<0>*)<sym> = t678;

    // 0x180b408ef: xor r14d, r15d
    *(bytes<0>*)<sym> = t679;

    // 0x180b408f2: mov ebx, r15d
    *(bytes<0>*)<sym> = t680;

    // 0x180b40935: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180b40a30: movzx ecx, r15b
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x180b40a7b: cmp rcx, rdi
    *(bytes<0>*)<sym> = t683;

    // 0x180b40a7e: adc r8d, 0
    *(bytes<0>*)<sym> = t684;

    // 0x180b40a82: cmp rsi, 1
    *(bytes<0>*)<sym> = t685;

    // 0x180b40a86: adc r8d, -1
    *(bytes<0>*)<sym> = t686;

    // 0x180b40a8a: sub r8d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x180b40a9d: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5054;

    // 0x180b40aa6: adc esi, -1
    *(bytes<0>*)<sym> = t688;

    // 0x180b40ab2: shr esi, 0x1a
    *(bytes<0>*)<sym> = t689;

    // 0x180b40ab5: and esi, 1
    *(bytes<0>*)<sym> = t690;

    // 0x180b40ab8: shr eax, 0x1a
    *(bytes<0>*)<sym> = t691;

    // 0x180b40abb: and eax, 1
    *(bytes<0>*)<sym> = t692;

    // 0x180b40b36: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t693;
    *(uint8_t*)0x7fff001fedae = t694;
    *(uint8_t*)0x7fff001fedad = t695;
    *(uint8_t*)0x7fff001fedac = t696;
    *(uint8_t*)0x7fff001fedab = t697;
    *(uint8_t*)0x7fff001fedaa = t698;
    *(uint8_t*)0x7fff001feda9 = t699;
    *(uint64_t*)0x7fff001feda8 = v5143;

    // 0x180b40be8: movzx edx, dl
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x180b40bf1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t702;
    *(uint8_t*)0x7fff001fedde = t703;
    *(uint8_t*)0x7fff001feddd = t704;
    *(uint8_t*)0x7fff001feddc = t705;
    *(uint8_t*)0x7fff001feddb = t706;
    *(uint8_t*)0x7fff001fedda = t707;
    *(uint8_t*)0x7fff001fedd9 = t708;
    *(uint64_t*)0x7fff001fedd8 = v5492;

    // 0x180b40bf9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t709;
    *(uint8_t*)0x7fff001fedb6 = t710;
    *(uint8_t*)0x7fff001fedb5 = t711;
    *(uint8_t*)0x7fff001fedb4 = t712;
    *(uint8_t*)0x7fff001fedb3 = t713;
    *(uint8_t*)0x7fff001fedb2 = t714;
    *(uint8_t*)0x7fff001fedb1 = t715;
    *(uint64_t*)0x7fff001fedb0 = v5509;

    // 0x180b40c13: cmp rsi, rax
    *(bytes<0>*)<sym> = t716;

    // 0x180b40c16: adc edx, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x180b40c3c: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t718;
    *(uint8_t*)0x7fff001fed3e = t719;
    *(uint8_t*)0x7fff001fed3d = t720;
    *(uint8_t*)0x7fff001fed3c = t721;
    *(uint8_t*)0x7fff001fed3b = t722;
    *(uint8_t*)0x7fff001fed3a = t723;
    *(uint8_t*)0x7fff001fed39 = t724;
    *(uint64_t*)0x7fff001fed38 = v4922;

    // 0x180b40c94: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t725;
    *(uint8_t*)0x7fff001fedd6 = t726;
    *(uint8_t*)0x7fff001fedd5 = t727;
    *(uint8_t*)0x7fff001fedd4 = t728;
    *(uint8_t*)0x7fff001fedd3 = t729;
    *(uint8_t*)0x7fff001fedd2 = t730;
    *(uint8_t*)0x7fff001fedd1 = t731;
    *(uint64_t*)0x7fff001fedd0 = v5725;

    // 0x180b40d43: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t732;
    *(uint8_t*)0x7fff001fed26 = t733;
    *(uint8_t*)0x7fff001fed25 = t734;
    *(uint8_t*)0x7fff001fed24 = t735;
    *(uint8_t*)0x7fff001fed23 = t736;
    *(uint8_t*)0x7fff001fed22 = t737;
    *(uint8_t*)0x7fff001fed21 = t738;
    *(uint64_t*)0x7fff001fed20 = v4936;

    // 0x180b40dd6: cmp r8, rax
    *(bytes<0>*)<sym> = t739;

    // 0x180b40e0a: and r10d, edx
    *(bytes<0>*)<sym> = t740;

    // 0x180b40e0d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t741;
    *(uint8_t*)0x7fff001fedfe = t742;
    *(uint8_t*)0x7fff001fedfd = t743;
    *(uint8_t*)0x7fff001fedfc = t744;
    *(uint8_t*)0x7fff001fedfb = t745;
    *(uint8_t*)0x7fff001fedfa = t746;
    *(uint8_t*)0x7fff001fedf9 = t747;
    *(uint64_t*)0x7fff001fedf8 = v6165;

    // 0x180b40e20: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t748;
    *(uint8_t*)0x7fff001fedee = t749;
    *(uint8_t*)0x7fff001feded = t750;
    *(uint8_t*)0x7fff001fedec = t751;
    *(uint8_t*)0x7fff001fedeb = t752;
    *(uint8_t*)0x7fff001fedea = t753;
    *(uint8_t*)0x7fff001fede9 = t754;
    *(uint64_t*)0x7fff001fede8 = v6201;

    // 0x180b40e35: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t755;
    *(uint8_t*)0x7fff001fed46 = t756;
    *(uint8_t*)0x7fff001fed45 = t757;
    *(uint8_t*)0x7fff001fed44 = t758;
    *(uint8_t*)0x7fff001fed43 = t759;
    *(uint8_t*)0x7fff001fed42 = t760;
    *(uint8_t*)0x7fff001fed41 = t761;
    *(uint64_t*)0x7fff001fed40 = v6226;

    // 0x180b40eb3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t762;
    *(uint8_t*)0x7fff001fed56 = t763;
    *(uint8_t*)0x7fff001fed55 = t764;
    *(uint8_t*)0x7fff001fed54 = t765;
    *(uint8_t*)0x7fff001fed53 = t766;
    *(uint8_t*)0x7fff001fed52 = t767;
    *(uint8_t*)0x7fff001fed51 = t768;
    *(uint64_t*)0x7fff001fed50 = v6367;

    // 0x180b40ec0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6384;

    // 0x180b40ee7: cmp rdx, rcx
    *(bytes<0>*)<sym> = t769;

    // 0x180b40f2b: cmp r11, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x180b40f3e: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t771;
    *(uint8_t*)0x7fff001fed36 = t772;
    *(uint8_t*)0x7fff001fed35 = t773;
    *(uint8_t*)0x7fff001fed34 = t774;
    *(uint8_t*)0x7fff001fed33 = t775;
    *(uint8_t*)0x7fff001fed32 = t776;
    *(uint8_t*)0x7fff001fed31 = t777;
    *(uint64_t*)0x7fff001fed30 = v6307;

    // 0x180b40f71: cmp r14, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x180b40f7c: and ecx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x180b40f83: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6625;

    // 0x180b40fb6: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t780;
    *(uint8_t*)0x7fff001fed2e = t781;
    *(uint8_t*)0x7fff001fed2d = t782;
    *(uint8_t*)0x7fff001fed2c = t783;
    *(uint8_t*)0x7fff001fed2b = t784;
    *(uint8_t*)0x7fff001fed2a = t785;
    *(uint8_t*)0x7fff001fed29 = t786;
    *(uint64_t*)0x7fff001fed28 = v6696;

    // 0x180b40fdb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6746;

    // 0x180b4105f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6892;

    // 0x180b41076: cmp r11, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x180b410ac: mov qword ptr [r12 + r14], rcx
    *(uint8_t*)0x7fff001fed87 = t788;
    *(uint8_t*)0x7fff001fed86 = t789;
    *(uint8_t*)0x7fff001fed85 = t790;
    *(uint8_t*)0x7fff001fed84 = t791;
    *(uint8_t*)0x7fff001fed83 = t792;
    *(uint8_t*)0x7fff001fed82 = t793;
    *(uint8_t*)0x7fff001fed81 = t794;
    *(uint64_t*)0x7fff001fed80 = v6975;

    // 0x180b410c9: cmp r11, rcx
    *(bytes<0>*)<sym> = t795;

    // 0x180b41109: cmp r9, rcx
    *(bytes<0>*)<sym> = t796;

    // 0x180b41114: and ecx, r12d
    *(bytes<0>*)<sym> = t797;

    // 0x180b41148: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t798;
    *(uint8_t*)0x7fff001fedc6 = t799;
    *(uint8_t*)0x7fff001fedc5 = t800;
    *(uint8_t*)0x7fff001fedc4 = t801;
    *(uint8_t*)0x7fff001fedc3 = t802;
    *(uint8_t*)0x7fff001fedc2 = t803;
    *(uint8_t*)0x7fff001fedc1 = t804;
    *(uint64_t*)0x7fff001fedc0 = v7172;

    // 0x180b411a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t805;
    *(uint8_t*)0x7fff001fedee = t806;
    *(uint8_t*)0x7fff001feded = t807;
    *(uint8_t*)0x7fff001fedec = t808;
    *(uint8_t*)0x7fff001fedeb = t809;
    *(uint8_t*)0x7fff001fedea = t810;
    *(uint8_t*)0x7fff001fede9 = t811;
    *(uint64_t*)0x7fff001fede8 = v7292;

    // 0x180b41207: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7423;

    // 0x180b4120e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7276;

    // 0x180b41219: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7456;

    // 0x180b41224: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7476;

    // 0x180b41233: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t812;
    *(uint8_t*)0x7fff001fee46 = t813;
    *(uint8_t*)0x7fff001fee45 = t814;
    *(uint8_t*)0x7fff001fee44 = t815;
    *(uint8_t*)0x7fff001fee43 = t816;
    *(uint8_t*)0x7fff001fee42 = t817;
    *(uint8_t*)0x7fff001fee41 = t818;
    *(uint64_t*)0x7fff001fee40 = v7300;

    // 0x180b41262: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t819;
    *(uint8_t*)0x7fff001fee4e = t820;
    *(uint8_t*)0x7fff001fee4d = t821;
    *(uint8_t*)0x7fff001fee4c = t822;
    *(uint8_t*)0x7fff001fee4b = t823;
    *(uint8_t*)0x7fff001fee4a = t824;
    *(uint8_t*)0x7fff001fee49 = t825;
    *(uint64_t*)0x7fff001fee48 = v7498;

    // 0x180b412b6: mov ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t826;

    // 0x180b412de: cmp rdi, rcx
    *(bytes<0>*)<sym> = t827;

    // 0x180b412e8: cmp rcx, r8
    *(bytes<0>*)<sym> = t828;

    // 0x180b412eb: sbb esi, 0
    *(bytes<0>*)<sym> = t829;

    // 0x180b41316: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7782;

    // 0x180b41352: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t830;
    *(uint8_t*)0x7fff001fee7e = t831;
    *(uint8_t*)0x7fff001fee7d = t832;
    *(uint8_t*)0x7fff001fee7c = t833;
    *(uint8_t*)0x7fff001fee7b = t834;
    *(uint8_t*)0x7fff001fee7a = t835;
    *(uint8_t*)0x7fff001fee79 = t836;
    *(uint64_t*)0x7fff001fee78 = v7874;

    // 0x180b413cc: cmp r8, r14
    *(bytes<0>*)<sym> = 0x400;

    // 0x180b413d5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x800;

    // 0x180b41433: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t837;
    *(uint8_t*)0x7fff001feebe = t838;
    *(uint8_t*)0x7fff001feebd = t839;
    *(uint8_t*)0x7fff001feebc = t840;
    *(uint8_t*)0x7fff001feebb = t841;
    *(uint8_t*)0x7fff001feeba = t842;
    *(uint8_t*)0x7fff001feeb9 = t843;
    *(uint64_t*)0x7fff001feeb8 = v8203;

    // 0x180b414b9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8359;

    // 0x180b41530: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t844;
    *(uint8_t*)0x7fff001feec6 = t845;
    *(uint8_t*)0x7fff001feec5 = t846;
    *(uint8_t*)0x7fff001feec4 = t847;
    *(uint8_t*)0x7fff001feec3 = t848;
    *(uint8_t*)0x7fff001feec2 = t849;
    *(uint8_t*)0x7fff001feec1 = t850;
    *(uint64_t*)0x7fff001feec0 = v8481;

    // 0x180b41537: mov qword ptr [r15 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t851;
    *(uint8_t*)0x7fff001feee6 = t852;
    *(uint8_t*)0x7fff001feee5 = t853;
    *(uint8_t*)0x7fff001feee4 = t854;
    *(uint8_t*)0x7fff001feee3 = t855;
    *(uint8_t*)0x7fff001feee2 = t856;
    *(uint8_t*)0x7fff001feee1 = t857;
    *(uint64_t*)0x7fff001feee0 = v8395;

    // 0x180b4156b: mov qword ptr [r15 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t858;
    *(uint8_t*)0x7fff001feefe = t859;
    *(uint8_t*)0x7fff001feefd = t860;
    *(uint8_t*)0x7fff001feefc = t861;
    *(uint8_t*)0x7fff001feefb = t862;
    *(uint8_t*)0x7fff001feefa = t863;
    *(uint8_t*)0x7fff001feef9 = t864;
    *(uint64_t*)0x7fff001feef8 = v8585;

    // 0x180b415a5: mov qword ptr [r15 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t865;
    *(uint8_t*)0x7fff001fef0e = t866;
    *(uint8_t*)0x7fff001fef0d = t867;
    *(uint8_t*)0x7fff001fef0c = t868;
    *(uint8_t*)0x7fff001fef0b = t869;
    *(uint8_t*)0x7fff001fef0a = t870;
    *(uint8_t*)0x7fff001fef09 = t871;
    *(uint64_t*)0x7fff001fef08 = v8670;

    // 0x180b4163f: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t872;
    *(uint8_t*)0x7fff001fef66 = t873;
    *(uint8_t*)0x7fff001fef65 = t874;
    *(uint8_t*)0x7fff001fef64 = t875;
    *(uint8_t*)0x7fff001fef63 = t876;
    *(uint8_t*)0x7fff001fef62 = t877;
    *(uint8_t*)0x7fff001fef61 = t878;
    *(uint64_t*)0x7fff001fef60 = v8864;

    // 0x180b41692: movzx r9d, bl
    *(bytes<0>*)<sym> = t879;
    *(bytes<0>*)<sym> = t880;

    // 0x180b41696: and r9d, r12d
    *(bytes<0>*)<sym> = t881;

    // 0x180b41699: or r9d, r14d
    *(bytes<0>*)<sym> = t882;

    // 0x180b41707: mov qword ptr [rsi + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t883;
    *(uint8_t*)0x7fff001fef7e = t884;
    *(uint8_t*)0x7fff001fef7d = t885;
    *(uint8_t*)0x7fff001fef7c = t886;
    *(uint8_t*)0x7fff001fef7b = t887;
    *(uint8_t*)0x7fff001fef7a = t888;
    *(uint8_t*)0x7fff001fef79 = t889;
    *(uint64_t*)0x7fff001fef78 = v9109;

    // 0x180b41772: mov qword ptr [rsi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t890;
    *(uint8_t*)0x7fff001fefb6 = t891;
    *(uint8_t*)0x7fff001fefb5 = t892;
    *(uint8_t*)0x7fff001fefb4 = t893;
    *(uint8_t*)0x7fff001fefb3 = t894;
    *(uint8_t*)0x7fff001fefb2 = t895;
    *(uint8_t*)0x7fff001fefb1 = t896;
    *(uint64_t*)0x7fff001fefb0 = v9273;

    // 0x180b4179d: mov qword ptr [rdi + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t897;
    *(uint8_t*)0x7fff001fefbe = t898;
    *(uint8_t*)0x7fff001fefbd = t899;
    *(uint8_t*)0x7fff001fefbc = t900;
    *(uint8_t*)0x7fff001fefbb = t901;
    *(uint8_t*)0x7fff001fefba = t902;
    *(uint8_t*)0x7fff001fefb9 = t903;
    *(uint64_t*)0x7fff001fefb8 = v9310;

    // 0x180b4180d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9417;

    // 0x1803b50cf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803b50d4;

    // 0x1803b50dc: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1803b50e1;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t904;
    *(uint8_t*)0x7fff001feff6 = t905;
    *(uint8_t*)0x7fff001feff5 = t906;
    *(uint8_t*)0x7fff001feff4 = t907;
    *(uint8_t*)0x7fff001feff3 = t908;
    *(uint8_t*)0x7fff001feff2 = t909;
    *(uint8_t*)0x7fff001feff1 = t910;
    *(uint64_t*)0x7fff001feff0 = v9682;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t911;
    *(uint8_t*)0x7fff001fefee = t912;
    *(uint8_t*)0x7fff001fefed = t913;
    *(uint8_t*)0x7fff001fefec = t914;
    *(uint8_t*)0x7fff001fefeb = t915;
    *(uint8_t*)0x7fff001fefea = t916;
    *(uint8_t*)0x7fff001fefe9 = t917;
    *(uint64_t*)0x7fff001fefe8 = v9686;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t918;
    *(uint8_t*)0x7fff001fefe6 = t919;
    *(uint8_t*)0x7fff001fefe5 = t920;
    *(uint8_t*)0x7fff001fefe4 = t921;
    *(uint8_t*)0x7fff001fefe3 = t922;
    *(uint8_t*)0x7fff001fefe2 = t923;
    *(uint8_t*)0x7fff001fefe1 = t924;
    *(uint64_t*)0x7fff001fefe0 = v9706;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9696;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t925;
    *(uint8_t*)0x7fff001fefd6 = t926;
    *(uint8_t*)0x7fff001fefd5 = t927;
    *(uint8_t*)0x7fff001fefd4 = t928;
    *(uint8_t*)0x7fff001fefd3 = t929;
    *(uint8_t*)0x7fff001fefd2 = t930;
    *(uint8_t*)0x7fff001fefd1 = t931;
    *(uint64_t*)0x7fff001fefd0 = v9702;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t932;
    *(uint8_t*)0x7fff001fefce = t933;
    *(uint8_t*)0x7fff001fefcd = t934;
    *(uint8_t*)0x7fff001fefcc = t935;
    *(uint8_t*)0x7fff001fefcb = t936;
    *(uint8_t*)0x7fff001fefca = t937;
    *(uint8_t*)0x7fff001fefc9 = t938;
    *(uint64_t*)0x7fff001fefc8 = v9660;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t939;
    *(uint8_t*)0x7fff001fefc6 = t940;
    *(uint8_t*)0x7fff001fefc5 = t941;
    *(uint8_t*)0x7fff001fefc4 = t942;
    *(uint8_t*)0x7fff001fefc3 = t943;
    *(uint8_t*)0x7fff001fefc2 = t944;
    *(uint8_t*)0x7fff001fefc1 = t945;
    *(uint64_t*)0x7fff001fefc0 = v9694;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t946;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t946;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xaa2a3fd8e7806d7a: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t947;
    *(uint8_t*)0x4eaf9338be00094c = t947;

    // 0xaa2a3fd8e7806d7c: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t948;
    *(uint8_t*)0x4eaf9338be00094c = t948;

    // 0xaa2a3fd8e7806d7e: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t949;
    *(uint8_t*)0x4eaf9338be00094c = t949;

    // 0xaa2a3fd8e7806d80: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t950;
    *(uint8_t*)0x4eaf9338be00094c = t950;

    // 0xaa2a3fd8e7806d82: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t951;
    *(uint8_t*)0x4eaf9338be00094c = t951;

    // 0xaa2a3fd8e7806d84: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t952;
    *(uint8_t*)0x4eaf9338be00094c = t952;

    // 0xaa2a3fd8e7806d86: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t953;
    *(uint8_t*)0x4eaf9338be00094c = t953;

    // 0xaa2a3fd8e7806d88: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t954;
    *(uint8_t*)0x4eaf9338be00094c = t954;

    // 0xaa2a3fd8e7806d8a: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t955;
    *(uint8_t*)0x4eaf9338be00094c = t955;

    // 0xaa2a3fd8e7806d8c: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t956;
    *(uint8_t*)0x4eaf9338be00094c = t956;

    // 0xaa2a3fd8e7806d8e: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t957;
    *(uint8_t*)0x4eaf9338be00094c = t957;

    // 0xaa2a3fd8e7806d90: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t958;
    *(uint8_t*)0x4eaf9338be00094c = t958;

    // 0xaa2a3fd8e7806d92: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t959;
    *(uint8_t*)0x4eaf9338be00094c = t959;

    // 0xaa2a3fd8e7806d94: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t960;
    *(uint8_t*)0x4eaf9338be00094c = t960;

    // 0xaa2a3fd8e7806d96: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t961;
    *(uint8_t*)0x4eaf9338be00094c = t961;

    // 0xaa2a3fd8e7806d98: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t962;
    *(uint8_t*)0x4eaf9338be00094c = t962;

    // 0xaa2a3fd8e7806d9a: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t963;
    *(uint8_t*)0x4eaf9338be00094c = t963;

    // 0xaa2a3fd8e7806d9c: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t964;
    *(uint8_t*)0x4eaf9338be00094c = t964;

    // 0xaa2a3fd8e7806d9e: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t965;
    *(uint8_t*)0x4eaf9338be00094c = t965;

    // 0xaa2a3fd8e7806da0: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t966;
    *(uint8_t*)0x4eaf9338be00094c = t966;

    // 0xaa2a3fd8e7806da2: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t967;
    *(uint8_t*)0x4eaf9338be00094c = t967;

    // 0xaa2a3fd8e7806da4: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t968;
    *(uint8_t*)0x4eaf9338be00094c = t968;

    // 0xaa2a3fd8e7806da6: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t969;
    *(uint8_t*)0x4eaf9338be00094c = t969;

    // 0xaa2a3fd8e7806da8: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t970;
    *(uint8_t*)0x4eaf9338be00094c = t970;

    // 0xaa2a3fd8e7806daa: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t971;
    *(uint8_t*)0x4eaf9338be00094c = t971;

    // 0xaa2a3fd8e7806dac: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t972;
    *(uint8_t*)0x4eaf9338be00094c = t972;

    // 0xaa2a3fd8e7806dae: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t973;
    *(uint8_t*)0x4eaf9338be00094c = t973;

    // 0xaa2a3fd8e7806db0: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t974;
    *(uint8_t*)0x4eaf9338be00094c = t974;

    // 0xaa2a3fd8e7806db2: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t975;
    *(uint8_t*)0x4eaf9338be00094c = t975;

    // 0xaa2a3fd8e7806db4: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t976;
    *(uint8_t*)0x4eaf9338be00094c = t976;

    // 0xaa2a3fd8e7806db6: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t977;
    *(uint8_t*)0x4eaf9338be00094c = t977;

    // 0xaa2a3fd8e7806db8: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t978;
    *(uint8_t*)0x4eaf9338be00094c = t978;

    // 0xaa2a3fd8e7806dba: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t979;
    *(uint8_t*)0x4eaf9338be00094c = t979;

    // 0xaa2a3fd8e7806dbc: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t980;
    *(uint8_t*)0x4eaf9338be00094c = t980;

    // 0xaa2a3fd8e7806dbe: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t981;
    *(uint8_t*)0x4eaf9338be00094c = t981;

    // 0xaa2a3fd8e7806dc0: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t982;
    *(uint8_t*)0x4eaf9338be00094c = t982;

    // 0xaa2a3fd8e7806dc2: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t983;
    *(uint8_t*)0x4eaf9338be00094c = t983;

    // 0xaa2a3fd8e7806dc4: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t984;
    *(uint8_t*)0x4eaf9338be00094c = t984;

    // 0xaa2a3fd8e7806dc6: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t985;
    *(uint8_t*)0x4eaf9338be00094c = t985;

    // 0xaa2a3fd8e7806dc8: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t986;
    *(uint8_t*)0x4eaf9338be00094c = t986;

    // 0xaa2a3fd8e7806dca: add byte ptr [rax], al
    *(uint8_t*)0x4eaf9338be00094c = t987;
    *(uint8_t*)0x4eaf9338be00094c = t987;
```
