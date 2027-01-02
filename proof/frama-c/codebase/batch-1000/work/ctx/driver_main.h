#ifndef RX_ONCE
#define RX_ONCE 0
#endif
/* The PHY or switch may succeed or fail: each outcome is its own case, so the two never blur together. */
static error_t initOk(NetInterface *interface) { proofPhyInit(interface); return NO_ERROR; }
static error_t initFail(NetInterface *interface) { error_t e = proofPhyInit(interface); return e ? e : ERROR_FAILURE; }
static const PhyDriver phy = {initOk, proofPhyVoid, proofPhyVoid, proofPhyVoid, proofPhyVoid}, phyBad = {initFail, proofPhyVoid, proofPhyVoid, proofPhyVoid, proofPhyVoid};
static const SwitchDriver sw = {initOk, proofPhyVoid, proofPhyVoid, proofPhyVoid, proofPhyVoid, NULL}, swBad = {initFail, proofPhyVoid, proofPhyVoid, proofPhyVoid, proofPhyVoid, NULL};
static NetInterface nif; static NetContext net; static union { NetBuffer b; uint8_t raw[sizeof(NetBuffer) + 2 * sizeof(ChunkDesc)]; } nb;
static void link(int which)
{
   int k; nif.netContext = &net; nif.phyDriver = which == 0 ? &phy : which == 2 ? &phyBad : NULL; nif.switchDriver = which == 1 ? &sw : which == 3 ? &swBad : NULL;
   nif.linkSpeed = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF); nif.duplexMode = (NicDuplexMode) Frama_C_interval(0, 2); nif.linkState = Frama_C_interval(0, 1); nif.promiscuous = Frama_C_interval(0, 1); nif.acceptAllMulticast = Frama_C_interval(0, 1);
   Frama_C_make_unknown((char *) &nif.macAddr, sizeof(nif.macAddr)); Frama_C_make_unknown((char *) nif.macAddrFilter, sizeof(nif.macAddrFilter));
}
void eva_main(void)
{
   int w, r; error_t e; NetTxAncillary anc;
   Frama_C_make_unknown((char *) &nb, sizeof(nb)); Frama_C_make_unknown((char *) &anc, sizeof(anc));
   nb.b.chunkCount = 2; nb.b.maxChunkCount = 2;
   //@ loop unroll 5;
   for(w = 0; w < 5; w++)
   {
      link(w); e = DRV.init(&nif);
      if(!e)
      {
         dma();
         //@ loop unroll 1;
         while(Frama_C_interval(0, 1))
         {
            int c = Frama_C_interval(0, 9); link(w);
            if(c == 0) DRV.tick(&nif); else if(c == 1) DRV.enableIrq(&nif); else if(c == 2) DRV.disableIrq(&nif);
            else if(c == 3) { if(w == 0 || !RX_ONCE) DRV.eventHandler(&nif); } else if(c == 4) DRV.sendPacket(&nif, &nb.b, 0, &anc);
            else if(c == 5) DRV.updateMacAddrFilter(&nif); else if(c == 6) { if(DRV.updateMacConfig != NULL) DRV.updateMacConfig(&nif); }
            else if(c == 7) { if(DRV.writePhyReg != NULL) DRV.writePhyReg(Frama_C_interval(0, 3), Frama_C_interval(0, 31), Frama_C_interval(0, 31), Frama_C_interval(0, 65535)); }
            else if(c == 8) { if(DRV.readPhyReg != NULL) DRV.readPhyReg(Frama_C_interval(0, 3), Frama_C_interval(0, 31), Frama_C_interval(0, 31)); }
            else irqs();
            dma();
         }
      }
   }
}
