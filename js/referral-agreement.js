/* ============================================================
   RE/MAX Inmomás — Role-Based Referral & Collaboration Agreement Generator
   ============================================================
   Generates a downloadable MS Word (.doc), live HTML preview,
   canonical SHA-256 model, and certified multi-page PDF with
   Official Corporate Electronic Seal & Audit Certificate:
   • embajador      → Acuerdo Marco de Embajador y Red Paraguas
   • colaborador    → Acuerdo de Colaboración Estratégica y Referidos
   • broker         → Acuerdo Marco de Agencia / Broker (Master Referral Agreement)
   • realtor_direct → Acuerdo Directo de Agente Inmobiliario (15%)
   • realtor_broker → Acuerdo de Agente Inmobiliario vía Broker (25%)
   ============================================================ */

;(function() {
  'use strict';

  window.App = window.App || {};

  const PDFLIB_URL = 'js/vendor/pdf-lib.min.js';

  const SHARED_CLAUSES = [
    {
      title: '6. Settlement &amp; Tax Compliance / Liquidación y Cumplimiento Fiscal',
      en: 'Referral fees shall be wired to Party A within <strong>30 business days</strong> of public deed closing before Notary in Spain and receipt of clear commission funds by RE/MAX Inmomás. Non-resident entities or professionals must provide a commercial invoice and a valid tax residency certificate (e.g., <strong>IRS Form W-8BEN-E / W-8BEN</strong> for US residents, or equivalent double-taxation treaty certificate) prior to payment to prevent local Spanish withholding tax.',
      es: 'Los honorarios se transferirán a la Parte A dentro de los <strong>30 días hábiles</strong> posteriores a la firma de escritura pública ante Notario en España y cobro efectivo de los honorarios por RE/MAX Inmomás. Las entidades o profesionales no residentes deberán aportar factura comercial y certificado de residencia fiscal (ej. formulario <strong>IRS W-8BEN-E / W-8BEN</strong> en EE. UU., o certificado equivalente de convenio de doble imposición) antes del pago para evitar retenciones fiscales en España.'
    },
    {
      title: '7. Duration &amp; Termination / Vigencia y Resolución',
      en: 'This Agreement is effective for an initial period of <strong>12 months</strong> from the date of signature, automatically renewing for successive 12-month periods unless either party provides <strong>60 days\' written notice</strong> of termination. Termination shall not affect rights on clients already registered prior to the termination date.',
      es: 'Este Acuerdo tendrá una vigencia inicial de <strong>12 meses</strong> desde la fecha de firma, renovándose automáticamente por períodos anuales sucesivos salvo preaviso por escrito de <strong>60 días</strong> por cualquiera de las partes. La resolución no afectará los derechos sobre clientes ya registrados con anterioridad.'
    },
    {
      title: '8. Governing Law / Ley Aplicable',
      en: 'This agreement is governed by the laws of Spain. Any disputes shall be submitted exclusively to the Courts of Alicante, Spain.',
      es: 'Este acuerdo se rige por la legislación española. Cualquier controversia se someterá exclusivamente a los Juzgados y Tribunales de Alicante, España.'
    },
    {
      title: '9. Electronic Execution, Binding Offer &amp; Activation / Contratación Electrónica, Oferta Vinculante y Activación',
      en: 'Publication of this Agreement in the official RE/MAX Inmomás / The Spain Connection Partner Portal constitutes a binding commercial offer by Megagestión Servicios Inmobiliarios S.L. (CIF B-54829767), authenticated by its Official Corporate Electronic Seal. Execution is perfected upon electronic signature and express acceptance by Party A within the Portal, entering into full legal force and effect upon administrative validation and activation in the Portal by Party B (without requiring a separate handwritten countersignature). Both Parties expressly acknowledge the full legal validity, binding nature, and evidentiary admissibility of this electronic execution and its Electronic Audit Certificate (UTC timestamp, IP address, verified account email, and SHA-256 document hash) pursuant to EU Regulation 910/2014 (eIDAS), Spanish Law 34/2002 (LSSI-CE), Articles 1254, 1258, and 1262 of the Spanish Civil Code, and, where applicable, the US ESIGN Act / UETA and Canadian Electronic Commerce Acts.',
      es: 'La puesta a disposición de este Acuerdo en el Portal oficial de RE/MAX Inmomás / The Spain Connection constituye una oferta mercantil vinculante emitida por Megagestión Servicios Inmobiliarios S.L. (CIF B-54829767), autenticada mediante su Sello Electrónico Corporativo Oficial. La contratación se perfecciona mediante la firma electrónica y aceptación expresa de la Parte A dentro del Portal, entrando en pleno vigor y efectos jurídicos tras su validación y activación administrativa en el Portal por la Parte B (sin necesidad de contrafirma manuscrita adicional). Ambas Partes reconocen expresamente la plena validez jurídica, fuerza vinculante y eficacia probatoria de esta firma electrónica y de su Certificado de Evidencia Electrónica (sello de tiempo UTC, dirección IP, correo autenticado y huella criptográfica SHA-256) conforme al Reglamento (UE) 910/2014 (eIDAS), la Ley 34/2002 (LSSI-CE), los artículos 1254, 1258 y 1262 del Código Civil español y, en lo aplicable, la normativa ESIGN Act / UETA (EE. UU.) y leyes de comercio electrónico de Canadá.'
    }
  ];

  function resolveTargetRole(userData, agentData, fallbackUser) {
    if (userData && userData.templateRole) {
      const tpl = String(userData.templateRole).trim().toLowerCase();
      if (tpl === 'realtor') return 'realtor_direct';
      if (['embajador', 'colaborador', 'broker', 'realtor_direct', 'realtor_broker'].includes(tpl)) {
        return tpl;
      }
    }
    if (agentData && String(agentData.role || '').trim().toLowerCase() === 'realtor') {
      return 'realtor_broker';
    }
    const raw = (userData && userData.role) || (fallbackUser && fallbackUser.role) || 'broker';
    const norm = String(raw).trim().toLowerCase();
    if (norm === 'realtor') {
      const targetUser = userData || fallbackUser || {};
      const hasBroker = Boolean(targetUser.brokerId || targetUser.brokerNameManual);
      return hasBroker ? 'realtor_broker' : 'realtor_direct';
    }
    if (['embajador', 'colaborador', 'broker', 'realtor_direct', 'realtor_broker'].includes(norm)) {
      return norm;
    }
    return 'broker';
  }

  function getDocRoleConfig(role) {
    const configs = {
      embajador: {
        role: 'embajador',
        docTitleEn: 'AMBASSADOR UMBRELLA & REFERRAL AGREEMENT',
        docTitleEs: 'Acuerdo Marco de Embajador Internacional y Red Paraguas',
        toastLabel: 'Acuerdo de Embajador exportado a Word (.doc)',
        filePrefix: 'Acuerdo_Embajador',
        refPrefix: 'INM-EMB',
        headerColor: '#92400e',
        partyATitle: 'Ambassador A — International Ambassador / Embajador Internacional (Red Paraguas)',
        bankBoxTitle: 'Ambassador A — Bank Account for Commission Wire / Cuenta Bancaria del Embajador',
        legalNameLabel: 'Legal Entity / Razón Social',
        taxIdLabel: 'Tax ID / EIN / NIF / CIF',
        signerLabel: 'Ambassador / Representante',
        licenseLabel: 'Prof. License / Licencia (Opc.)',
        extraRowLabel: 'Umbrella Scope / Alcance',
        sigHeaderA: 'Ambassador A — International Ambassador / Embajador A',
        sigDefaultTitle: 'International Ambassador / Embajador Internacional',
        clauses: [
          {
            title: '1. Purpose &amp; Umbrella Scope / Objeto y Alcance del Paraguas',
            en: 'The purpose of this Agreement is to establish the terms under which Ambassador A acts as an International Ambassador for Broker B (RE/MAX Inmomás), both by referring prospective international buyers directly and by onboarding and coordinating an Umbrella Network of Brokers (25%), Direct Agents/Realtors (15%), and Strategic Collaborators (10%) interested in the Alicante, Costa Blanca, and Spanish real estate markets.',
            es: 'El objeto de este Acuerdo es establecer las condiciones bajo las cuales el Embajador A actúa como Embajador Internacional para RE/MAX Inmomás (Corredor B), tanto refiriendo compradores internacionales de forma directa como incorporando y coordinando bajo su Red Paraguas a Brokers (25%), Agentes Directos (15%) y Colaboradores Estratégicos (10%) interesados en el mercado inmobiliario de Alicante, Costa Blanca y España.'
          },
          {
            title: '2. B2B Commercial &amp; Network Relationship / Relación Mercantil Internacional B2B',
            en: 'This agreement constitutes an independent international business-to-business (B2B) commercial representation, network coordination, and client-introduction contract. Ambassador A operates independently in their jurisdiction of origin and does not require real estate licensing or registration in Spain to receive international referral or umbrella coordination fees.',
            es: 'Este acuerdo constituye un contrato mercantil internacional independiente (B2B) de representación comercial, coordinación de red y presentación de clientes. El Embajador A opera de forma independiente en su jurisdicción de origen y no requiere colegiación ni licencia inmobiliaria en España para percibir honorarios internacionales de referido o de paraguas.'
          },
          {
            title: '3. Commission &amp; Umbrella Structure / Estructura de Comisiones y Paraguas (+15% / 25%)',
            en: 'For every closed purchase originated by Brokers (25%), Direct Agents (15%), or Collaborators (10%) registered under Ambassador A\'s Umbrella Network, RE/MAX Inmomás shall pay Ambassador A an additional Umbrella override of <strong>15% (fifteen percent)</strong> of the gross buyer-side commission collected, funded entirely by RE/MAX Inmomás without deducting from the referred partner\'s fee. For direct buyers referred personally by Ambassador A without an intermediate partner, RE/MAX Inmomás shall pay Ambassador A <strong>25% (twenty-five percent)</strong>.',
            es: 'Por cada compraventa cerrada originada por Brokers (25%), Agentes Directos (15%) o Colaboradores (10%) registrados bajo la Red Paraguas del Embajador A, RE/MAX Inmomás abonará al Embajador A una participación adicional de paraguas del <strong>15% (quince por ciento)</strong> de la comisión bruta del lado comprador cobrada, asumida íntegramente por RE/MAX Inmomás sin restar del porcentaje del socio vinculado. Por compradores directos referidos personalmente por el Embajador A sin socio intermedio, RE/MAX Inmomás abonará el <strong>25% (veinticinco por ciento)</strong>.',
            exampleHtml: `
              <div class="example-box">
                <strong>💡 Umbrella &amp; Direct Examples / Ejemplos de Liquidación (€400,000 Purchase → €20,000 Buyer Fee):</strong><br>
                • <strong>Umbrella Network (+15%):</strong> Ambassador A receives <strong>€3,000 EUR</strong> while Broker keeps 25% (€5,000), Direct Agent keeps 15% (€3,000), or Collaborator keeps 10% (€2,000).<br>
                • <strong>Direct Buyer Referral (25%):</strong> Ambassador A receives <strong>€5,000 EUR</strong> (wire/transferencia).
              </div>`,
            examplePlain: 'Umbrella & Direct Examples (€400,000 Purchase -> €20,000 Buyer Fee): Umbrella Network (+15%): Ambassador A receives €3,000 EUR while Broker keeps 25% (€5,000), Direct Agent keeps 15% (€3,000), or Collaborator keeps 10% (€2,000). Direct Buyer Referral (25%): Ambassador A receives €5,000 EUR (wire/transfer).'
          },
          {
            title: '4. Payment &amp; Network Hierarchy Rules / Liquidación y Reglas de Jerarquía',
            en: 'All fees due to Ambassador A shall be paid directly to Ambassador A\'s designated bank account. Within the Umbrella Network: Brokers (25%) may group Agents and Collaborators (10%); Direct Agents (15%) may hang under Ambassador A (never having Collaborators beneath an Agent); and Collaborators (10%) may operate directly under Ambassador A or under a Broker (never under an Agent).',
            es: 'Todos los honorarios correspondientes al Embajador A se abonarán directamente en la cuenta bancaria designada por el Embajador A. Dentro de la Red Paraguas: los Brokers (25%) pueden agrupar Agentes y Colaboradores (10%); los Agentes Directos (15%) pueden colgar del Embajador A (sin tener nunca Colaboradores debajo de un Agente); y los Colaboradores (10%) pueden operar bajo el Embajador A o bajo un Broker (nunca debajo de un Agente).'
          },
          {
            title: '5. Umbrella &amp; Client Protection Period / Protección de Red y Clientes',
            en: 'Each direct buyer registered by Ambassador A in the Portal is protected for <strong>24 months</strong> from registration. Professionals (Brokers, Direct Agents, and Collaborators) registered through Ambassador A\'s unique Umbrella Link remain attributed to Ambassador A\'s network while this Agreement remains active.',
            es: 'Cada comprador directo registrado por el Embajador A en el Portal queda protegido durante <strong>24 meses</strong> desde su registro. Los profesionales (Brokers, Agentes Directos y Colaboradores) dados de alta mediante el enlace único de Paraguas del Embajador A permanecerán vinculados a su red mientras este Acuerdo continúe vigente.'
          }
        ]
      },

      colaborador: {
        role: 'colaborador',
        docTitleEn: 'STRATEGIC COLLABORATOR REFERRAL AGREEMENT (10% SUCCESS FEE)',
        docTitleEs: 'Acuerdo de Colaboración Estratégica y Referidos Internacionales (10% a Éxito)',
        toastLabel: 'Acuerdo de Colaborador (10%) exportado a Word (.doc)',
        filePrefix: 'Acuerdo_Colaborador',
        refPrefix: 'INM-COL',
        headerColor: '#5b21b6',
        partyATitle: 'Collaborator A — Strategic Collaborator / Colaborador Estratégico Referente',
        bankBoxTitle: 'Collaborator A — Bank Account for Referral Fee Wire / Cuenta Bancaria del Colaborador',
        legalNameLabel: 'Company or Firm / Razón Social',
        taxIdLabel: 'Tax ID / EIN / NIF / CIF',
        signerLabel: 'Collaborator / Firmante',
        licenseLabel: 'Registration / Actividad (Opc.)',
        extraRowLabel: 'Hierarchy &amp; Scope / Modalidad',
        sigHeaderA: 'Collaborator A — Strategic Collaborator / Colaborador A',
        sigDefaultTitle: 'Strategic Collaborator / Colaborador Estratégico',
        clauses: [
          {
            title: '1. Purpose &amp; Hierarchy Scope / Objeto y Reglas de Vinculación',
            en: 'The purpose of this Agreement is to establish the terms under which Collaborator A may introduce and refer prospective international buyers (clients) to RE/MAX Inmomás (Party B) for the acquisition of real estate in Alicante, the Costa Blanca region, and Spain. Collaborator A may operate directly with RE/MAX Inmomás, linked under a Broker, or linked under an International Ambassador, <strong>but may never be subordinated under an individual Real Estate Agent/Realtor</strong>.',
            es: 'El objeto de este Acuerdo es establecer las condiciones bajo las cuales el Colaborador A podrá presentar y referir compradores internacionales (clientes) a RE/MAX Inmomás (Parte B) para la adquisición de bienes inmuebles en Alicante, la Costa Blanca y España. El Colaborador A podrá operar directamente con RE/MAX Inmomás, vinculado bajo un Broker o bajo un Embajador Internacional, <strong>pero nunca podrá depender ni colgar jerárquicamente de un Agente inmobiliario individual</strong>.'
          },
          {
            title: '2. B2B Non-Brokerage Introduction &amp; US Safeguard / Colaboración Mercantil y Salvaguarda Normativa',
            en: 'This agreement represents an independent professional/commercial client-introduction contract (suitable for law firms, tax advisors, wealth managers, relocation consultants, chambers of commerce, or business connectors). Collaborator A acts strictly as an introducer without real estate brokerage mediation. Where mandatory local law (e.g., certain US state real estate statutes) restricts transaction-contingent referral fees to licensed brokerages, the Parties shall comply with applicable local regulations.',
            es: 'Este acuerdo constituye un contrato mercantil independiente de presentación de clientes (orientado a despachos jurídicos, asesores fiscales o patrimoniales, consultores de relocalización, cámaras o conectores profesionales). El Colaborador A actúa exclusivamente como presentador internacional sin intermediación inmobiliaria. Cuando la normativa local imperativa (p. ej. leyes estatales en EE. UU.) restrinja pagos a éxito sobre operaciones inmobiliarias a agencias con licencia, las Partes observarán estrictamente dicha legislación local.'
          },
          {
            title: '3. Success-Based Referral Fee (10%) / Honorarios de Colaboración a Éxito (10%)',
            en: 'Strictly contingent upon the successful public-deed closing and collection of fees, RE/MAX Inmomás shall pay Collaborator A a success-based referral fee of <strong>10% (ten percent)</strong> of the gross buyer-side commission effectively collected by RE/MAX Inmomás on that transaction.',
            es: 'Única y exclusivamente a éxito tras el cierre en escritura pública y el cobro efectivo de honorarios, RE/MAX Inmomás abonará al Colaborador A unos honorarios de colaboración del <strong>10% (diez por ciento)</strong> de la comisión bruta del lado comprador efectivamente percibida por RE/MAX Inmomás en dicha operación.',
            exampleHtml: `
              <div class="example-box">
                <strong>💡 Example / Ejemplo (10% Success-Based Collaborator Fee):</strong><br>
                • Purchase price / Precio de compra: <strong>€400,000</strong><br>
                • Gross buyer commission (5%) / Comisión bruta comprador (5%): <strong>€20,000</strong><br>
                • Success fee to Collaborator A (10%) / Pago a éxito Colaborador A: <strong>€2,000 EUR</strong> (wire/transferencia)
              </div>`,
            examplePlain: 'Example (10% Success-Based Collaborator Fee): Purchase price €400,000 -> Gross buyer commission (5%) €20,000 -> Success fee to Collaborator A (10%): €2,000 EUR (wire/transfer).'
          },
          {
            title: '4. Direct Collaborator Settlement / Pago Directo al Colaborador',
            en: 'All referral fees are paid directly by RE/MAX Inmomás to Collaborator A\'s designated bank account upon issuance of the corresponding commercial/professional invoice. Collaborator A is solely responsible for their own tax and professional obligations in their country of fiscal residence.',
            es: 'Todos los honorarios de referido se abonan directamente por RE/MAX Inmomás en la cuenta bancaria designada por el Colaborador A previa emisión de la factura comercial o profesional correspondiente. El Colaborador A es el único responsable del cumplimiento de sus obligaciones fiscales en su país de residencia.'
          },
          {
            title: '5. Client Lock Period / Vigencia de Protección del Cliente',
            en: 'Each client referred and registered by Collaborator A in the Collaborator Portal is protected for a period of <strong>24 months</strong> from the date of registration. Collaborator A is entitled to the 10% referral fee for any property purchase completed by that client through RE/MAX Inmomás during this period.',
            es: 'Cada cliente referido y registrado por el Colaborador A en el Portal de Colaboradores queda protegido durante un periodo de <strong>24 meses</strong> desde la fecha de alta. El Colaborador A tendrá derecho a los honorarios del 10% sobre cualquier compra formalizada por dicho cliente con RE/MAX Inmomás durante ese plazo.'
          }
        ]
      },

      broker: {
        role: 'broker',
        docTitleEn: 'BROKERAGE MASTER REFERRAL AGREEMENT (25%)',
        docTitleEs: 'Acuerdo Marco de Colaboración para Broker / Agencia Inmobiliaria (25%)',
        toastLabel: 'Acuerdo de Broker (25%) exportado a Word (.doc)',
        filePrefix: 'Acuerdo_Broker',
        refPrefix: 'INM-BRK',
        headerColor: '#003da5',
        partyATitle: 'Broker A — Referring Brokerage / Agencia Broker Referente',
        bankBoxTitle: 'Broker A — Corporate Bank Account for Commission Wire / Cuenta Bancaria de la Agencia',
        legalNameLabel: 'Legal Name / Razón Social',
        taxIdLabel: 'Tax ID / EIN / NIF / CIF',
        signerLabel: 'Broker of Record / Representante',
        licenseLabel: 'Brokerage License # / Licencia',
        extraRowLabel: 'Coverage / Cobertura',
        sigHeaderA: 'Broker A — Referring Brokerage / Representante Broker A',
        sigDefaultTitle: 'Managing Broker / Broker of Record',
        clauses: [
          {
            title: '1. Purpose &amp; Brokerage Umbrella Scope / Objeto y Alcance de Agencia',
            en: 'The purpose of this Master Referral Agreement is to establish the terms under which Broker A (directly or through any licensed Realtor/Agent affiliated with Broker A\'s office) may refer prospective international buyers to Broker B (RE/MAX Inmomás) for the purchase of real estate in Alicante, the Costa Blanca region, and Spain. Non-agent Strategic Collaborators linked under Broker A\'s structure are governed by their specific 10% Collaborator schedule.',
            es: 'El objeto de este Acuerdo Marco es establecer las condiciones bajo las cuales el Broker A (directamente o a través de cualquiera de los Agentes/Realtors adscritos a su oficina/paraguas) podrá referir compradores internacionales al Corredor B (RE/MAX Inmomás) para la compra de inmuebles en Alicante, la Costa Blanca y España. Los Colaboradores Estratégicos no agentes vinculados a la estructura del Broker A se rigen por su acuerdo específico de Colaborador (10% a éxito).'
          },
          {
            title: '2. B2B Brokerage Relationship / Relación Comercial entre Agencias B2B',
            en: 'This agreement represents a business-to-business (B2B) real estate brokerage referral contract. Broker A is a legally licensed brokerage in its jurisdiction of origin and Broker B is a licensed real estate entity in Spain. As an international referral, Broker A and its affiliated agents do not require licensing in Spain to receive this B2B referral fee.',
            es: 'Este acuerdo representa un contrato mercantil B2B de referido entre agencias inmobiliarias. El Broker A es una agencia legalmente autorizada en su jurisdicción de origen y el Corredor B es una entidad inmobiliaria establecida en España. Al tratarse de un referido internacional, ni el Broker A ni sus agentes requieren licencia española para percibir estos honorarios.'
          },
          {
            title: '3. Commission Structure (25%) / Estructura de Comisión (25%)',
            en: 'For every client referred by Broker A or its affiliated Realtors whose property acquisition in Spain is successfully closed, Broker B shall pay Broker A a referral fee of <strong>25% (twenty-five percent)</strong> of the gross buyer-side commission received by Broker B on that transaction.',
            es: 'Por cada cliente referido por el Broker A o por los Realtors de su equipo cuya compra de propiedad en España se cierre exitosamente, el Corredor B abonará al Broker A una comisión de referido del <strong>25% (veinticinco por ciento)</strong> de la comisión bruta del lado comprador cobrada por el Corredor B en dicha operación.',
            exampleHtml: `
              <div class="example-box">
                <strong>💡 Example / Ejemplo (25% Brokerage Split):</strong><br>
                • Purchase price / Precio de compra: <strong>€400,000</strong><br>
                • Gross buyer commission (5%) / Comisión bruta (5%): <strong>€20,000</strong><br>
                • Referral fee to Broker A (25%) / Pago a Agencia Broker A: <strong>€5,000 EUR</strong> (wire/transferencia)
              </div>`,
            examplePlain: 'Example (25% Brokerage Split): Purchase price €400,000 -> Gross buyer commission (5%) €20,000 -> Referral fee to Broker A (25%): €5,000 EUR (wire/transfer).'
          },
          {
            title: '4. Broker-to-Broker Compensation / Compensación de Agencia a Agencia',
            en: 'All referral fees are paid strictly Broker-to-Broker to Broker A\'s corporate bank account. Broker A is solely responsible for any internal commission split with the referring Realtor/Agent within its brokerage.',
            es: 'Todos los honorarios de referido se abonan estrictamente de Agencia a Agencia (Broker-to-Broker) en la cuenta corporativa del Broker A. El Broker A es el único responsable del reparto interno de comisión con el Agente/Realtor referente de su oficina.'
          },
          {
            title: '5. Client Lock Period / Vigencia del Referido',
            en: 'Each referred client registered in the Partner Portal under Broker A or its team is protected for a period of <strong>24 months</strong> from registration. Broker A is entitled to the referral fee for any transaction completed by that client in Spain during this period.',
            es: 'Cada cliente referido y registrado en el Portal de Socios bajo el Broker A o su equipo queda protegido durante <strong>24 meses</strong> desde su alta. El Broker A tendrá derecho a la comisión de referido por cualquier compra completada por dicho cliente en España durante este periodo.'
          }
        ]
      },

      realtor_direct: {
        role: 'realtor_direct',
        docTitleEn: 'DIRECT REAL ESTATE AGENT REFERRAL AGREEMENT (15%)',
        docTitleEs: 'Acuerdo Directo de Colaboración para Agente Inmobiliario (15%)',
        toastLabel: 'Acuerdo Directo de Agente (15%) exportado a Word (.doc)',
        filePrefix: 'Acuerdo_Agente_Directo',
        refPrefix: 'INM-AGD',
        headerColor: '#047857',
        partyATitle: 'Agent A — Direct Referring Real Estate Agent / Agente Inmobiliario Referente Directo',
        bankBoxTitle: 'Agent A — Bank Account for Direct Commission Wire / Cuenta Bancaria del Agente',
        legalNameLabel: 'Professional or Entity / Titular Fiscal',
        taxIdLabel: 'Tax ID / SSN / EIN / NIF',
        signerLabel: 'Referring Agent / Agente Firmante',
        licenseLabel: 'Real Estate License # / Licencia',
        extraRowLabel: 'Hierarchy &amp; Scope / Modalidad',
        sigHeaderA: 'Agent A — Direct Referring Agent / Agente Directo A',
        sigDefaultTitle: 'Real Estate Agent / Agente Inmobiliario Independiente',
        clauses: [
          {
            title: '1. Purpose &amp; Hierarchy Scope / Objeto y Reglas de Jerarquía',
            en: 'The purpose of this Agreement is to establish the terms under which Agent A signs directly with RE/MAX Inmomás (Broker B) to refer prospective international buyers for the purchase of real estate in Alicante, the Costa Blanca region, and Spain. Agent A may operate directly with RE/MAX Inmomás or linked under an International Ambassador\'s Umbrella Network (preserving Agent A\'s full 15% fee intact). <strong>No Collaborators may ever be registered or subordinated beneath Agent A.</strong>',
            es: 'El objeto de este Acuerdo es establecer las condiciones bajo las cuales el Agente A firma directamente con RE/MAX Inmomás (Corredor B) para referir compradores internacionales interesados en adquirir inmuebles en Alicante, la Costa Blanca y España. El Agente A podrá operar de forma directa con RE/MAX Inmomás o vinculado bajo la Red Paraguas de un Embajador Internacional (manteniendo íntegro su 15%). <strong>En ningún caso podrán colgar ni vincularse Colaboradores debajo del Agente A.</strong>'
          },
          {
            title: '2. Direct Contracting Eligibility &amp; Local Compliance / Capacidad de Contratación Directa',
            en: 'Agent A represents and warrants that, under the laws and brokerage rules of Agent A\'s jurisdiction of origin, Agent A has full legal and professional authority to contract and invoice international referral fees directly. Where local real estate law (e.g., certain US states or Canadian provinces) requires referral compensation to be routed exclusively through a Managing Broker, collaboration shall instead be formalized via the 25% Brokerage Master Agreement.',
            es: 'El Agente A declara y garantiza que, conforme a la normativa profesional y mercantil de su jurisdicción de origen, cuenta con plena capacidad legal para contratar y facturar directamente honorarios internacionales de referido. En aquellas jurisdicciones donde la ley exija canalizar el cobro exclusivamente a través de un Managing Broker o Agencia (p. ej. determinados estados de EE. UU. o provincias de Canadá), la colaboración deberá articularse mediante el Acuerdo Marco de Broker (25%).'
          },
          {
            title: '3. Direct Agent Commission Structure (15%) / Estructura de Comisión Directa al Agente (15%)',
            en: 'When this Agreement is executed directly with Agent A and paid directly to Agent A, RE/MAX Inmomás shall pay Agent A a referral fee of <strong>15% (fifteen percent)</strong> of the gross buyer-side commission effectively collected by RE/MAX Inmomás upon successful closing.',
            es: 'Cuando el acuerdo se suscribe directamente con el Agente A y el pago se realiza directamente al Agente A, RE/MAX Inmomás abonará al Agente A unos honorarios de referido del <strong>15% (quince por ciento)</strong> de la comisión bruta del lado comprador efectivamente cobrada por RE/MAX Inmomás tras el cierre exitoso.',
            exampleHtml: `
              <div class="example-box">
                <strong>💡 Example / Ejemplo (15% Direct Agent Split):</strong><br>
                • Purchase price / Precio de compra: <strong>€400,000</strong><br>
                • Gross buyer commission (5%) / Comisión bruta comprador (5%): <strong>€20,000</strong><br>
                • Direct fee to Agent A (15%) / Pago directo al Agente A: <strong>€3,000 EUR</strong> (wire/transferencia)
              </div>`,
            examplePlain: 'Example (15% Direct Agent Split): Purchase price €400,000 -> Gross buyer commission (5%) €20,000 -> Direct fee to Agent A (15%): €3,000 EUR (wire/transfer).'
          },
          {
            title: '4. Direct Settlement to Agent / Liquidación Directa al Agente',
            en: 'All referral fees under this Direct Agreement are wired directly by RE/MAX Inmomás to Agent A\'s designated bank account upon issuance of the corresponding invoice. Agent A is solely responsible for tax reporting and regulatory compliance in their jurisdiction.',
            es: 'Todos los honorarios devengados bajo este Acuerdo Directo se transfieren directamente por RE/MAX Inmomás a la cuenta bancaria designada por el Agente A previa emisión de la factura correspondiente. El Agente A es el único responsable de sus obligaciones fiscales y regulatorias en su país.'
          },
          {
            title: '5. Client Lock Period / Vigencia de Protección del Cliente',
            en: 'Each client registered through Agent A\'s personalized link or Portal account is protected under Agent A\'s name for <strong>24 months</strong> from the date of registration.',
            es: 'Cada cliente registrado a través del enlace personalizado o cuenta del Portal del Agente A queda protegido bajo su titularidad durante <strong>24 meses</strong> desde la fecha de registro.'
          }
        ]
      },

      realtor_broker: {
        role: 'realtor_broker',
        docTitleEn: 'REALTOR / AGENT REFERRAL AGREEMENT (VIA BROKERAGE — 25%)',
        docTitleEs: 'Acuerdo de Colaboración de Agente Inmobiliario (Vía Broker — 25%)',
        toastLabel: 'Acuerdo de Agente vía Broker (25%) exportado a Word (.doc)',
        filePrefix: 'Acuerdo_Realtor_Broker',
        refPrefix: 'INM-REA',
        headerColor: '#047857',
        partyATitle: 'Party A — Referring Brokerage &amp; Realtor / Agencia y Agente Referente',
        bankBoxTitle: 'Party A — Brokerage Bank Account for Commission Wire / Cuenta Bancaria de la Agencia',
        legalNameLabel: 'Brokerage Legal Name / Agencia',
        taxIdLabel: 'Tax ID / EIN / NIF / CIF',
        signerLabel: 'Managing Broker / Broker Resp.',
        licenseLabel: 'License # / Nº Licencia',
        extraRowLabel: 'Referring Realtor / Agente',
        sigHeaderA: 'Party A — Managing Broker &amp; Referring Realtor / Agencia y Agente A',
        sigDefaultTitle: 'Managing Broker (with Referring Realtor Acknowledgment)',
        clauses: [
          {
            title: '1. Purpose &amp; Scope / Objeto y Alcance',
            en: 'The purpose of this Agreement is to formalize the referral collaboration under which the Referring Realtor/Agent, operating through their licensed Brokerage (Party A), refers prospective international buyers to Broker B (RE/MAX Inmomás) for the purchase of real estate in Alicante, the Costa Blanca region, and Spain. Collaborators may never be subordinated under an individual Agent.',
            es: 'El objeto de este Acuerdo es formalizar la colaboración mediante la cual el Agente Inmobiliario / Realtor Referente, operando a través de su Agencia/Brokerage autorizada (Parte A), refiere compradores internacionales a RE/MAX Inmomás (Corredor B) para la adquisición de inmuebles en Alicante, la Costa Blanca y España. Nunca podrán colgar Colaboradores debajo de un Agente.'
          },
          {
            title: '2. B2B International Referral / Referido Internacional B2B',
            en: 'This agreement represents an international B2B real estate referral contract. Party A is duly licensed in its jurisdiction of origin and Broker B is a licensed real estate entity in Spain. Neither the Brokerage nor the Referring Realtor requires Spanish licensing to earn international referral fees.',
            es: 'Este acuerdo constituye un contrato internacional B2B de referido inmobiliario. La Parte A cuenta con autorización legal en su jurisdicción de origen y RE/MAX Inmomás opera legalmente en España. Ni la Agencia ni el Realtor Referente requieren licencia española para devengar estos honorarios internacionales.'
          },
          {
            title: '3. Commission Structure via Brokerage (25%) / Estructura de Comisión vía Agencia (25%)',
            en: 'For every client referred by the Referring Realtor through Party A\'s Brokerage whose property purchase in Spain is successfully closed, Broker B shall pay Party A\'s Brokerage a referral fee of <strong>25% (twenty-five percent)</strong> of the gross buyer-side commission received by Broker B on that transaction (note: where an Agent contracts directly without a Brokerage, the Direct Agent rate is 15%).',
            es: 'Por cada cliente referido por el Agente / Realtor Referente a través de su Agencia (Parte A) cuya compra en España se cierre exitosamente, RE/MAX Inmomás abonará a la Agencia (Parte A) una comisión de referido del <strong>25% (veinticinco por ciento)</strong> de la comisión bruta del lado comprador cobrada en dicha transacción (nota: cuando el Agente contrata directamente sin Broker, la tarifa de Agente Directo es del 15%).',
            exampleHtml: `
              <div class="example-box">
                <strong>💡 Example / Ejemplo (25% Brokerage Channel Split):</strong><br>
                • Purchase price / Precio de compra: <strong>€400,000</strong><br>
                • Gross buyer commission (5%) / Comisión bruta (5%): <strong>€20,000</strong><br>
                • Referral fee to Brokerage Party A (25%) / Pago a la Agencia Parte A: <strong>€5,000 EUR</strong> (for internal split with Realtor)
              </div>`,
            examplePlain: 'Example (25% Brokerage Channel Split): Purchase price €400,000 -> Gross buyer commission (5%) €20,000 -> Referral fee to Brokerage Party A (25%): €5,000 EUR (for internal split with Realtor).'
          },
          {
            title: '4. Brokerage Settlement &amp; Realtor Attribution / Liquidación a Agencia y Atribución al Agente',
            en: 'In compliance with real estate regulations, referral fees are wired to Party A\'s Brokerage corporate bank account, attributing the transaction to the named Referring Realtor so Party A may disburse the Realtor\'s internal share promptly.',
            es: 'De conformidad con la normativa inmobiliaria aplicable, los honorarios se transfieren a la cuenta bancaria corporativa de la Agencia (Parte A) con atribución expresa al Agente / Realtor Referente, para su correspondiente liquidación interna.'
          },
          {
            title: '5. Client Lock Period / Vigencia de Protección del Cliente',
            en: 'Each client registered through the Referring Realtor\'s personalized link or Portal account is protected under their name for <strong>24 months</strong> from the date of registration.',
            es: 'Cada cliente registrado a través del enlace personalizado o cuenta del Portal del Agente / Realtor Referente queda protegido bajo su titularidad durante <strong>24 meses</strong> desde la fecha de registro.'
          }
        ]
      }
    };

    return configs[role] || configs.broker;
  }

  const AGREEMENT_LANG_OPTIONS = [
    { code: 'en',    label: '🇺🇸 English (Global / US)' },
    { code: 'es',    label: '🇪🇸 Español (España)' },
    { code: 'fr',    label: '🇨🇦 Français (Canada)' },
    { code: 'en-ca', label: '🇨🇦 English (Canada)' },
    { code: 'fr-eu', label: '🇫🇷 Français (Europe)' },
    { code: 'nl',    label: '🇳🇱 Nederlands (NL / BE)' },
    { code: 'sv',    label: '🇸🇪 Svenska (Sverige)' },
    { code: 'bg',    label: '🇧🇬 Български (BG)' },
    { code: 'it',    label: '🇮🇹 Italiano (Italia)' },
    { code: 'ru',    label: '🇷🇺 Русский (RU)' }
  ];

  function resolveAgreementLang(explicitLang) {
    const supported = ['en-ca', 'fr-eu', 'en', 'es', 'fr', 'nl', 'ru', 'bg', 'it', 'sv'];
    const pick = (v) => {
      const s = String(v || '').trim().toLowerCase();
      return supported.includes(s) ? s : null;
    };
    if (pick(explicitLang)) return pick(explicitLang);
    if (typeof document !== 'undefined' && document.body) {
      const cl = document.body.classList;
      for (const lg of supported) {
        if (cl.contains('lang-' + lg) || cl.contains('lang-mode-' + lg)) return lg;
      }
    }
    if (window.App && typeof window.App.getLanguage === 'function') {
      const al = pick(window.App.getLanguage());
      if (al) return al;
    }
    try {
      const stored = pick(localStorage.getItem('remax_lang'));
      if (stored) return stored;
    } catch (_) {}
    return 'en';
  }

  function localizeAgreementConfig(baseCfg, lang) {
    if (lang === 'es') {
      const esClauses = baseCfg.clauses.map(cl => ({
        ...cl,
        en: cl.es,
        es: cl.en
      }));
      const esShared = SHARED_CLAUSES.map(cl => ({
        ...cl,
        en: cl.es,
        es: cl.en
      }));
      return {
        cfg: {
          ...baseCfg,
          docTitleEn: baseCfg.docTitleEs,
          docTitleEs: baseCfg.docTitleEn,
          filePrefix: `${baseCfg.filePrefix}_ES`,
          clauses: esClauses
        },
        shared: esShared,
        lang: 'es'
      };
    }
    const i18n = window.App && window.App.agreementI18n && window.App.agreementI18n[lang];
    if (!i18n || !i18n.roles || !i18n.roles[baseCfg.role]) {
      const normLang = (lang === 'en-ca') ? 'en-ca' : 'en';
      return {
        cfg: { ...baseCfg, filePrefix: `${baseCfg.filePrefix}_${normLang.toUpperCase()}` },
        shared: SHARED_CLAUSES,
        lang: normLang
      };
    }
    const r = i18n.roles[baseCfg.role];
    const esPart = (s) => {
      const parts = String(s || '').split(' / ');
      return parts.length > 1 ? parts[parts.length - 1] : '';
    };
    const joinBilingual = (loc, orig) => {
      if (!loc) return orig;
      const es = esPart(orig);
      return es && !loc.includes(es) ? `${loc} / ${es}` : loc;
    };
    const localizedClauses = baseCfg.clauses.map((cl, idx) => {
      const tr = (r.clauses && r.clauses[idx]) || {};
      return {
        title: joinBilingual(tr.title, cl.title),
        en: tr.text || cl.en,
        es: cl.es,
        exampleHtml: tr.exampleHtml || cl.exampleHtml,
        examplePlain: tr.examplePlain || cl.examplePlain
      };
    });
    const localizedShared = SHARED_CLAUSES.map((cl, idx) => {
      const tr = (i18n.shared && i18n.shared[idx]) || {};
      return {
        title: joinBilingual(tr.title, cl.title),
        en: tr.text || cl.en,
        es: cl.es
      };
    });
    const cfg = {
      ...baseCfg,
      docTitleEn: r.docTitle || baseCfg.docTitleEn,
      toastLabel: r.toastLabel || baseCfg.toastLabel,
      filePrefix: `${baseCfg.filePrefix}_${lang.toUpperCase()}`,
      partyATitle: joinBilingual(r.partyATitle, baseCfg.partyATitle),
      bankBoxTitle: joinBilingual(r.bankBoxTitle, baseCfg.bankBoxTitle),
      legalNameLabel: joinBilingual(r.legalNameLabel, baseCfg.legalNameLabel),
      taxIdLabel: joinBilingual(r.taxIdLabel, baseCfg.taxIdLabel),
      signerLabel: joinBilingual(r.signerLabel, baseCfg.signerLabel),
      licenseLabel: joinBilingual(r.licenseLabel, baseCfg.licenseLabel),
      extraRowLabel: joinBilingual(r.extraRowLabel, baseCfg.extraRowLabel),
      sigHeaderA: joinBilingual(r.sigHeaderA, baseCfg.sigHeaderA),
      sigDefaultTitle: joinBilingual(r.sigDefaultTitle, baseCfg.sigDefaultTitle),
      clauses: localizedClauses
    };
    return { cfg, shared: localizedShared, lang };
  }

  function decodeHtmlAndStrip(raw) {
    return String(raw || '')
      .replace(/<br\s*\/?>/gi, '\n')
      .replace(/<\/(p|div|li|tr|h[1-6])>/gi, '\n')
      .replace(/<[^>]*>/g, '')
      .replace(/&amp;/g, '&')
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/&quot;/g, '"')
      .replace(/&#39;/g, "'")
      .replace(/&nbsp;/g, ' ')
      .replace(/&bull;/g, '-')
      .replace(/&copy;/g, '(c)')
      .replace(/&euro;/g, 'EUR')
      .replace(/&rarr;/g, '->')
      .replace(/[ \t]+\n/g, '\n')
      .replace(/\n{3,}/g, '\n\n')
      .trim();
  }

  function sanitizeWinAnsi(raw) {
    let s = decodeHtmlAndStrip(raw);
    const replacements = {
      '→': '->',
      '←': '<-',
      '↔': '<->',
      '•': '-',
      '·': '-',
      '–': '-',
      '—': '-',
      '‘': "'",
      '’': "'",
      '“': '"',
      '”': '"',
      '…': '...',
      '€': 'EUR ',
      '✅': '[OK]',
      '✓': '[OK]',
      '✔': '[OK]',
      '❌': '[X]',
      '⚠️': '[!]',
      '⚠': '[!]',
      '💡': '*',
      '👑': '',
      '🤝': '',
      '🏢': '',
      '🏠': '',
      '📋': '',
      '✍️': '',
      '✍': '',
      '🔐': '',
      '📄': '',
      '📥': '',
      '👁️': '',
      '👁': '',
      '🔔': '',
      '🕒': '',
      '1️⃣': '1.',
      '2️⃣': '2.',
      '3️⃣': '3.',
      '\u00A0': ' ',
      '\u200B': '',
      '\uFE0F': ''
    };
    Object.keys(replacements).forEach(k => {
      s = s.split(k).join(replacements[k]);
    });
    // Strip any character outside standard WinAnsi range (printable ASCII 0x20-0x7E and Latin-1 0xA0-0xFF, plus newline)
    let out = '';
    for (let i = 0; i < s.length; i++) {
      const code = s.charCodeAt(i);
      if (code === 10 || (code >= 32 && code <= 126) || (code >= 160 && code <= 255)) {
        out += s[i];
      }
    }
    return out.replace(/ +/g, ' ').replace(/EUR\s+([0-9])/g, 'EUR $1').trim();
  }

  function escHtml(val) {
    return (App.utils && typeof App.utils.escapeHtml === 'function')
      ? App.utils.escapeHtml(String(val ?? ''))
      : String(val ?? '')
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;')
          .replace(/'/g, '&#39;');
  }

  function formatUtcAndMadrid(isoString) {
    if (!isoString) return '—';
    try {
      const d = new Date(isoString);
      if (isNaN(d.getTime())) return String(isoString);
      const utc = d.toISOString().replace('T', ' ').slice(0, 19) + ' UTC';
      return utc;
    } catch (_) {
      return String(isoString);
    }
  }

  function buildAgreementModel(userData, agentData, signatureOverride, options) {
    const opts = options || {};
    const isTemplate = Boolean(userData && userData.isTemplate);
    const sessionUser = (App.auth && typeof App.auth.getCurrentUser === 'function') ? App.auth.getCurrentUser() : null;
    const user = isTemplate ? {} : (userData || sessionUser || {});
    const targetRole = resolveTargetRole(userData, agentData, user);
    const activeLang = resolveAgreementLang(opts.lang || (userData && userData.agreementLang) || (signatureOverride && signatureOverride.agreementLang));
    const localized = localizeAgreementConfig(getDocRoleConfig(targetRole), activeLang);
    const cfg = localized.cfg;
    const sharedClauses = localized.shared;
    const cd = user.contractCompanyData || {};
    const agent = agentData || {};
    const sigRec = signatureOverride || (!isTemplate ? (user.agreementSignature || null) : null);

    const userFullName = `${user.firstName || ''} ${user.lastName || ''}`.trim();
    const isDirectSignerRole = ['embajador', 'colaborador', 'broker', 'realtor_direct'].includes(targetRole);

    const signerName = isTemplate
      ? '___________________'
      : (sigRec && sigRec.signerName) ||
        cd.brokerFullName || cd.brokerSignerName ||
        (isDirectSignerRole ? userFullName : (user.brokerNameManual || userFullName)) ||
        '___________________';

    const signerTitle = (sigRec && sigRec.signerTitle) || cfg.sigDefaultTitle;

    const legalEntity = isTemplate
      ? '___________________'
      : (cd.companyLegalName || user.agencyName || (['colaborador', 'realtor_direct'].includes(targetRole) ? userFullName : user.brokerNameManual) || '___________________');

    const taxId      = isTemplate ? '___________________' : (cd.taxId || '___________________');
    const licenseNum = isTemplate ? '___________________' : (cd.licenseNumber || (targetRole === 'embajador' || targetRole === 'colaborador' ? 'N/A (No requerida)' : '___________________'));
    const fiscalAddr = isTemplate ? '___________________' : (cd.fiscalAddress || '___________________');
    const email      = isTemplate ? '___________________' : (cd.brokerEmail || cd.brokerSignerEmail || user.email || '___________________');
    const phone      = isTemplate ? '___________________' : (cd.brokerPhone || cd.brokerSignerPhone || user.phone || '___________________');
    const country    = isTemplate ? '___________________' : (cd.country || cd.fiscalCountry || user.country || 'United States / Canada');

    let extraRowValue = '___________________';
    const agentName = (agent.firstName && agent.lastName)
      ? `${agent.firstName} ${agent.lastName}`.trim()
      : (agent.name || ((targetRole === 'realtor_broker' || targetRole === 'realtor_direct') && userFullName ? userFullName : ''));
    const agentEmail = agent.email || ((targetRole === 'realtor_broker' || targetRole === 'realtor_direct') && user.email ? user.email : '');

    if (targetRole === 'embajador') {
      const embCode = (!isTemplate && user.referralCode) ? ` (${user.referralCode})` : '';
      extraRowValue = isTemplate
        ? 'Direct Buyers (25%) + Umbrella Network (+15%)'
        : `Paraguas Embajador (+15%) + Clientes Directos (25%)${embCode}`;
    } else if (targetRole === 'colaborador') {
      extraRowValue = '10% Success Fee — Direct / Under Broker / Under Ambassador';
    } else if (targetRole === 'broker') {
      extraRowValue = '25% Brokerage Split — Agents & Linked Collaborators (10%)';
    } else if (targetRole === 'realtor_direct') {
      extraRowValue = '15% Direct Agent Agreement — Direct / Under Ambassador';
    } else {
      extraRowValue = isTemplate
        ? '___________________ (___________________)'
        : `${agentName || '___________________'}${agentEmail ? ` (${agentEmail})` : ''}`;
    }

    const bankHolder  = isTemplate ? '___________________' : (cd.bankAccountHolder || cd.companyLegalName || (['colaborador', 'realtor_direct'].includes(targetRole) ? userFullName : '') || '___________________');
    const bankName    = isTemplate ? '___________________' : (cd.bankName || '___________________');
    const bankAccount = isTemplate ? '___________________' : (cd.bankAccountNumber || '___________________');
    const bankSwift   = isTemplate ? '___________________' : (cd.bankSwiftRouting || '___________________');
    const bankAddress = isTemplate ? '___________________' : (cd.bankAddress || '___________________');

    const refSeed = (user.id || 'TPL').toString().replace(/[^A-Za-z0-9]/g, '').slice(-4).toUpperCase() || '0001';
    const docRefCode = (sigRec && sigRec.docRefCode)
      ? sigRec.docRefCode
      : `${cfg.refPrefix}-${refSeed}-${Date.now().toString().slice(-6)}`;

    const docDateObj = (sigRec && sigRec.signedAtUtc) ? new Date(sigRec.signedAtUtc) : new Date();
    const today = isNaN(docDateObj.getTime())
      ? new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })
      : docDateObj.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });

    const allClauses = [...cfg.clauses, ...sharedClauses];
    const isActivated = Boolean(
      !isTemplate && (
        user.agreementStatus === 'signed' ||
        user.agreementSigned === true ||
        (sigRec && sigRec.status === 'signed')
      )
    );
    const isPartnerSigned = Boolean(
      !isTemplate && (
        isActivated ||
        user.agreementStatus === 'partner_signed' ||
        (sigRec && (sigRec.status === 'partner_signed' || sigRec.signedAtUtc))
      )
    );

    const validatedDateText = (sigRec && sigRec.validatedAtUtc)
      ? formatUtcAndMadrid(sigRec.validatedAtUtc)
      : (user.agreementSignedAt ? formatUtcAndMadrid(user.agreementSignedAt) : '');

    const partyASignedDateText = (sigRec && sigRec.signedAtUtc)
      ? formatUtcAndMadrid(sigRec.signedAtUtc)
      : '___________________________';

    const partyASignatureVisualHtml = (sigRec && sigRec.signatureDataUrl)
      ? `<div style="margin:10pt 0 6pt; padding:6pt; border:1pt dashed #cbd5e1; border-radius:4pt; background:#ffffff; text-align:center;">
           <img src="${sigRec.signatureDataUrl}" alt="Partner Electronic Signature" style="max-height:54px; max-width:100%; object-fit:contain;" />
           <div style="font-size:7.5pt; color:#047857; font-weight:bold; margin-top:2pt;">Electronic Signature Recorded (${escHtml(sigRec.signatureMode === 'typed' ? 'Typed' : 'Drawn')})</div>
         </div>`
      : `<div class="sig-line" style="margin-top:30pt;"></div><p class="sig-field">Signature / Firma</p>`;

    const sealStatusBadgeHtml = isActivated
      ? `<div style="margin-top:8pt; padding:4pt 8pt; background:#dcfce7; border:1pt solid #16a34a; color:#166534; font-weight:bold; font-size:8.5pt; text-align:center;">
           VALIDATED &amp; ACTIVE / VALIDADO Y ACTIVO<br>
           <span style="font-weight:normal; font-size:7.8pt;">${escHtml(validatedDateText)}</span>
         </div>`
      : `<div style="margin-top:8pt; padding:4pt 8pt; background:#eff6ff; border:1pt solid #1d4ed8; color:#1e40af; font-weight:bold; font-size:8.5pt; text-align:center;">
           BINDING OFFER — ACTIVE UPON PORTAL VALIDATION<br>
           <span style="font-weight:normal; font-size:7.8pt;">Oferta vinculante · Activo tras validación en Portal</span>
         </div>`;

    const dynamicClausesHtml = allClauses.map(cl => `
      <div class="clause">
        <h3>${cl.title}</h3>
        <p>${cl.en}</p>
        ${cl.exampleHtml || ''}
        <span class="lang-divider">${cl.es}</span>
      </div>
    `).join('');

    const realtorAckBlockHtml = targetRole === 'realtor_broker' ? `
      <br>
      <div class="sig-line"></div>
      <p class="sig-field">Referring Realtor / Agente Referente: <strong>${escHtml(isTemplate ? '___________________' : (agentName || '___________________'))}</strong></p>
    ` : '';

    const html = `
<!DOCTYPE html>
<html xmlns:o="urn:schemas-microsoft-com:office:office"
      xmlns:w="urn:schemas-microsoft-com:office:word"
      xmlns="http://www.w3.org/TR/REC-html40">
<head>
  <meta charset="UTF-8">
  <title>${escHtml(cfg.docTitleEn)} — RE/MAX Inmomás</title>
  <!--[if gte mso 9]>
  <xml>
    <w:WordDocument>
      <w:View>Print</w:View>
      <w:Zoom>100</w:Zoom>
      <w:DoNotOptimizeForBrowser/>
    </w:WordDocument>
  </xml>
  <![endif]-->
  <style>
    @page {
      size: A4;
      margin: 2cm 2cm;
    }
    body {
      font-family: 'Calibri', 'Segoe UI', Arial, sans-serif;
      font-size: 10.5pt;
      color: #2c3e50;
      line-height: 1.5;
    }
    h1 { font-size: 16pt; color: ${cfg.headerColor}; text-align: center; margin-bottom: 2pt; font-weight: bold; }
    h2 { font-size: 12pt; color: #e11b22; text-align: center; margin-bottom: 16pt; font-weight: 600; }
    h3 { font-size: 11pt; color: ${cfg.headerColor}; font-weight: bold; margin-top: 16pt; margin-bottom: 6pt; border-bottom: 1.5pt solid ${cfg.headerColor}; padding-bottom: 2pt; }
    .header-bar {
      border-top: 4pt solid #e11b22;
      border-bottom: 2pt solid ${cfg.headerColor};
      padding: 12pt 0;
      margin-bottom: 20pt;
      text-align: center;
    }
    .header-bar p { color: #7f8c8d; margin: 4pt 0 0; font-size: 10pt; text-transform: uppercase; letter-spacing: 1pt; }
    .doc-ref { text-align: right; font-size: 9pt; color: #95a5a6; margin-bottom: 16pt; border-bottom: 1pt solid #ecf0f1; padding-bottom: 8pt; }
    table { width: 100%; border-collapse: collapse; margin-bottom: 20pt; }
    td, th { border: 1pt solid #bdc3c7; padding: 7pt 10pt; font-size: 10pt; vertical-align: middle; }
    th { background-color: #f4f6f9; color: ${cfg.headerColor}; font-weight: bold; width: 34%; text-align: left; }
    .broker-title { font-size: 10.5pt; font-weight: bold; color: #ffffff; background: ${cfg.headerColor}; padding: 7pt 12pt; margin-bottom: 0; border: 1pt solid ${cfg.headerColor}; }
    .example-box { background: #f8f9fa; border-left: 3pt solid #e11b22; padding: 10pt 14pt; margin: 10pt 0; font-size: 10pt; color: #34495e; }
    .lang-divider { display: block; color: #7f8c8d; font-size: 9.5pt; font-style: italic; margin-top: 4pt; line-height: 1.4; }
    .clause { margin-bottom: 16pt; text-align: justify; }
    .signatures { margin-top: 32pt; page-break-inside: avoid; }
    .sig-field { font-size: 10pt; color: #2c3e50; margin: 4pt 0; }
    .sig-line { border-bottom: 1pt solid #2c3e50; margin: 24pt 0 4pt; width: 90%; }
    .corp-seal { border: 2pt solid #003da5; background: #f8fbff; padding: 10pt 12pt; border-radius: 6pt; }
    .corp-seal-header { background: #003da5; color: #ffffff; font-size: 8.5pt; font-weight: bold; letter-spacing: 0.8pt; text-align: center; padding: 4pt 6pt; margin: -10pt -12pt 8pt; text-transform: uppercase; }
    .footer { margin-top: 30pt; padding-top: 12pt; border-top: 1pt solid #ecf0f1; font-size: 8.5pt; color: #95a5a6; text-align: center; }
  </style>
</head>
<body>

  <!-- Header -->
  <div class="header-bar">
    <img src="https://proyecto-internacional.vercel.app/LOGO_NUEVO_REMAX_Inmom%C3%A1s_RGB_AZUL-01.png" alt="RE/MAX Inmomás" style="height:60px;">
    <p>International Referral Division / División Internacional de Referidos · The Spain Connection</p>
  </div>

  <p style="text-align:center; margin-bottom:4pt;">
    <strong style="font-size:15pt; color:${cfg.headerColor};">${escHtml(cfg.docTitleEn)}</strong>
  </p>
  <p style="text-align:center; font-size:11pt; color:#e11b22; margin-bottom:6pt; font-weight:bold;">
    ${escHtml(cfg.docTitleEs)}
  </p>
  <p class="doc-ref">
    Date / Fecha: <strong>${today}</strong> &nbsp;|&nbsp; Ref: <strong>${escHtml(docRefCode)}</strong>
  </p>

  <!-- Party A & Party B Cards -->
  <table>
    <tr>
      <td style="width:50%; vertical-align:top; padding:0;">
        <div class="broker-title">${cfg.partyATitle}</div>
        <table style="margin-bottom:0; border-top:none;">
          <tr><th>${escHtml(cfg.legalNameLabel)}</th><td>${escHtml(legalEntity)}</td></tr>
          <tr><th>${escHtml(cfg.taxIdLabel)}</th><td>${escHtml(taxId)}</td></tr>
          <tr><th>${escHtml(cfg.signerLabel)}</th><td>${escHtml(signerName)}</td></tr>
          <tr><th>${escHtml(cfg.licenseLabel)}</th><td>${escHtml(licenseNum)}</td></tr>
          <tr><th>Registered Address / Domicilio</th><td>${escHtml(fiscalAddr)}</td></tr>
          <tr><th>Country / País</th><td>${escHtml(country)}</td></tr>
          <tr><th>Email</th><td>${escHtml(email)}</td></tr>
          <tr><th>Phone / Teléfono</th><td>${escHtml(phone)}</td></tr>
          <tr><th>${escHtml(cfg.extraRowLabel)}</th><td>${escHtml(extraRowValue)}</td></tr>
        </table>
      </td>
      <td style="width:4%; border:none; background:none;"></td>
      <td style="width:46%; vertical-align:top; padding:0;">
        <div class="broker-title" style="background:#003da5; border-color:#003da5;">Party B — Receiving Brokerage / Agencia Receptora</div>
        <table style="margin-bottom:0; border-top:none;">
          <tr><th>Legal Name / Razón Social</th><td>Megagestión Servicios Inmobiliarios S.L. (RE/MAX Inmomás)</td></tr>
          <tr><th>CIF (Tax ID)</th><td>B-54829767</td></tr>
          <tr><th>Managing Broker</th><td><strong>José Martínez Sánchez</strong></td></tr>
          <tr><th>Registered Address / Domicilio</th><td>Carrer Conrado del Campo 16, 03204, Elche (Alicante)</td></tr>
          <tr><th>Country / País</th><td>Spain / España</td></tr>
          <tr><th>Email</th><td>jose.martinez@remax.es</td></tr>
          <tr><th>Phone / Teléfono</th><td>+34 647 86 19 68</td></tr>
        </table>
      </td>
    </tr>
  </table>

  <!-- Bank Account Details for Party A -->
  <table>
    <tr>
      <td colspan="4" class="broker-title" style="background:#1e3a8a; border-color:#1e3a8a;">
        ${escHtml(cfg.bankBoxTitle)}
      </td>
    </tr>
    <tr>
      <th style="width:22%;">Account Holder / Titular</th>
      <td style="width:28%;">${escHtml(bankHolder)}</td>
      <th style="width:22%;">Bank Name / Banco</th>
      <td style="width:28%;">${escHtml(bankName)}</td>
    </tr>
    <tr>
      <th>Account # / IBAN</th>
      <td>${escHtml(bankAccount)}</td>
      <th>SWIFT / BIC / Routing (ABA)</th>
      <td>${escHtml(bankSwift)}</td>
    </tr>
    <tr>
      <th>Bank Address / Dirección</th>
      <td colspan="3">${escHtml(bankAddress)}</td>
    </tr>
  </table>

  <!-- Clauses 1 to 9 -->
  ${dynamicClausesHtml}

  <!-- Signatures & Corporate Electronic Seal -->
  <div class="signatures">
    <h3 style="text-align:center; border:none; margin-bottom:16pt;">Electronic Execution &amp; Corporate Seal / Firma Electrónica y Sello Corporativo</h3>
    <table>
      <tr>
        <td style="width:48%; vertical-align:top; padding:12pt;">
          <strong>${cfg.sigHeaderA}</strong>
          ${partyASignatureVisualHtml}
          <p class="sig-field">Print Name / Nombre: <strong>${escHtml(signerName)}</strong></p>
          <p class="sig-field">Role / Cargo: <strong>${escHtml(signerTitle)}</strong></p>
          ${realtorAckBlockHtml}
          <p class="sig-field">Date / Fecha: <strong>${escHtml(partyASignedDateText)}</strong></p>
          ${isPartnerSigned && sigRec && sigRec.sha256 ? `<p class="sig-field" style="font-size:8pt; color:#64748b;">Ref: ${escHtml(docRefCode)} · Hash: ${escHtml(String(sigRec.sha256).slice(0, 16))}…</p>` : ''}
        </td>
        <td style="width:4%; border:none; background:none;"></td>
        <td style="width:48%; vertical-align:top; padding:12pt;">
          <div class="corp-seal">
            <div class="corp-seal-header">Official Corporate Electronic Seal · Sello Electrónico</div>
            <p class="sig-field" style="font-weight:bold; color:#003da5;">Megagestión Servicios Inmobiliarios S.L.</p>
            <p class="sig-field"><strong>RE/MAX Inmomás · The Spain Connection</strong></p>
            <p class="sig-field">CIF: <strong>B-54829767</strong> · Elche (Alicante), Spain</p>
            <p class="sig-field">Authorized Rep. / Representante: <strong>José Martínez Sánchez</strong> (Managing Broker)</p>
            ${sealStatusBadgeHtml}
          </div>
        </td>
      </tr>
    </table>
  </div>

  <!-- Footer -->
  <div class="footer">
    Megagestión Servicios Inmobiliarios S.L. (RE/MAX Inmomás) &bull; Carrer Conrado del Campo 16, 03204, Elche (Alicante), Spain &bull; CIF: B-54829767 &bull; jose.martinez@remax.es &bull; +34 647 86 19 68<br>
    &copy; ${new Date().getFullYear()} Megagestión Servicios Inmobiliarios. All Rights Reserved / Reservados todos los derechos.
  </div>

</body>
</html>`;

    const fields = {
      legalEntity,
      taxId,
      signerName,
      signerTitle,
      licenseNum,
      fiscalAddr,
      country,
      email,
      phone,
      extraRowValue,
      bankHolder,
      bankName,
      bankAccount,
      bankSwift,
      bankAddress,
      agentName,
      agentEmail,
      today,
      isTemplate,
      isActivated,
      isPartnerSigned,
      validatedDateText,
      partyASignedDateText
    };

    const canonicalParts = [
      `VERSION=2.0-electronic`,
      `ROLE=${targetRole}`,
      `TITLE_EN=${decodeHtmlAndStrip(cfg.docTitleEn)}`,
      `TITLE_ES=${decodeHtmlAndStrip(cfg.docTitleEs)}`,
      `PARTY_A_LEGAL=${legalEntity}`,
      `PARTY_A_TAX=${taxId}`,
      `PARTY_A_SIGNER=${signerName}`,
      `PARTY_A_LICENSE=${licenseNum}`,
      `PARTY_A_ADDR=${fiscalAddr}`,
      `PARTY_A_COUNTRY=${country}`,
      `PARTY_A_EMAIL=${email}`,
      `PARTY_A_PHONE=${phone}`,
      `PARTY_A_SCOPE=${extraRowValue}`,
      `BANK_HOLDER=${bankHolder}`,
      `BANK_NAME=${bankName}`,
      `BANK_ACCOUNT=${bankAccount}`,
      `BANK_SWIFT=${bankSwift}`,
      `BANK_ADDR=${bankAddress}`,
      `PARTY_B=Megagestion Servicios Inmobiliarios S.L.|B-54829767|Jose Martinez Sanchez|Carrer Conrado del Campo 16, 03204, Elche (Alicante), Spain`,
      ...allClauses.map((c, idx) =>
        `CLAUSE_${idx + 1}=${decodeHtmlAndStrip(c.title)}|EN:${decodeHtmlAndStrip(c.en)}|ES:${decodeHtmlAndStrip(c.es)}`
      )
    ];

    return {
      targetRole,
      activeLang: localized.lang,
      cfg,
      fields,
      clauses: allClauses,
      docRefCode,
      signatureRecord: sigRec,
      canonicalText: canonicalParts.join('\n'),
      html
    };
  }

  // Pure-JS SHA-256 fallback (used when crypto.subtle is absent, e.g. non-HTTPS localhost or Node VM)
  function sha256Fallback(ascii) {
    function rightRotate(value, amount) {
      return (value >>> amount) | (value << (32 - amount));
    }
    const mathPow = Math.pow;
    const maxWord = mathPow(2, 32);
    const lengthProperty = 'length';
    let i, j;
    let result = '';
    const words = [];
    const asciiBitLength = ascii[lengthProperty] * 8;
    const hash = sha256Fallback.h = sha256Fallback.h || [];
    const k = sha256Fallback.k = sha256Fallback.k || [];
    let primeCounter = k[lengthProperty];
    const isComposite = {};
    for (let candidate = 2; primeCounter < 64; candidate++) {
      if (!isComposite[candidate]) {
        for (i = 0; i < 313; i += candidate) {
          isComposite[i] = candidate;
        }
        hash[primeCounter] = (mathPow(candidate, 0.5) * maxWord) | 0;
        k[primeCounter++] = (mathPow(candidate, 1 / 3) * maxWord) | 0;
      }
    }
    ascii += '\x80';
    while (ascii[lengthProperty] % 64 - 56) ascii += '\x00';
    for (i = 0; i < ascii[lengthProperty]; i++) {
      j = ascii.charCodeAt(i);
      if (j >> 8) return '';
      words[i >> 2] |= j << ((3 - i) % 4) * 8;
    }
    words[words[lengthProperty]] = ((asciiBitLength / maxWord) | 0);
    words[words[lengthProperty]] = (asciiBitLength);
    for (j = 0; j < words[lengthProperty];) {
      const w = words.slice(j, j += 16);
      const oldHash = hash;
      const working = hash.slice(0, 8);
      for (i = 0; i < 64; i++) {
        const w15 = w[i - 15], w2 = w[i - 2];
        const a = working[0], e = working[4];
        const temp1 = working[7]
          + (rightRotate(e, 6) ^ rightRotate(e, 11) ^ rightRotate(e, 25))
          + ((e & working[5]) ^ ((~e) & working[6]))
          + k[i]
          + (w[i] = (i < 16) ? w[i] : (
            w[i - 16]
            + (rightRotate(w15, 7) ^ rightRotate(w15, 18) ^ (w15 >>> 3))
            + w[i - 7]
            + (rightRotate(w2, 17) ^ rightRotate(w2, 19) ^ (w2 >>> 10))
          ) | 0);
        const temp2 = (rightRotate(a, 2) ^ rightRotate(a, 13) ^ rightRotate(a, 22))
          + ((a & working[1]) ^ (a & working[2]) ^ (working[1] & working[2]));
        working.unshift((temp1 + temp2) | 0);
        working[4] = (working[4] + temp1) | 0;
      }
      for (i = 0; i < 8; i++) {
        hash[i] = (working[i] + oldHash[i]) | 0;
      }
    }
    for (i = 0; i < 8; i++) {
      for (j = 3; j + 1; j--) {
        const b = (hash[i] >> (j * 8)) & 255;
        result += ((b < 16) ? 0 : '') + b.toString(16);
      }
    }
    sha256Fallback.h = null;
    return result;
  }

  async function computeAgreementHash(text) {
    const str = String(text || '');
    try {
      if (typeof window !== 'undefined' && window.crypto && window.crypto.subtle && typeof TextEncoder !== 'undefined') {
        const bytes = new TextEncoder().encode(str);
        const digest = await window.crypto.subtle.digest('SHA-256', bytes);
        return Array.from(new Uint8Array(digest)).map(b => b.toString(16).padStart(2, '0')).join('');
      }
    } catch (_) {}
    // UTF-8 encode to byte-string for pure-JS fallback
    const utf8 = unescape(encodeURIComponent(str));
    return sha256Fallback(utf8);
  }

  function loadPdfLib() {
    if (typeof window !== 'undefined' && window.PDFLib) {
      return Promise.resolve(window.PDFLib);
    }
    if (typeof globalThis !== 'undefined' && globalThis.PDFLib) {
      return Promise.resolve(globalThis.PDFLib);
    }
    if (typeof document === 'undefined') {
      return Promise.reject(new Error('PDFLib is not loaded and document is unavailable.'));
    }
    return new Promise((resolve, reject) => {
      const existing = document.querySelector(`script[src^="${PDFLIB_URL}"]`);
      if (existing && window.PDFLib) {
        return resolve(window.PDFLib);
      }
      const script = document.createElement('script');
      script.src = PDFLIB_URL + '?v=20261203';
      script.async = true;
      script.onload = () => {
        if (window.PDFLib) resolve(window.PDFLib);
        else reject(new Error('pdf-lib loaded but window.PDFLib was not exposed.'));
      };
      script.onerror = () => reject(new Error('Failed to load pdf-lib.min.js'));
      document.head.appendChild(script);
    });
  }

  function hexToRgbTuple(hex) {
    const clean = String(hex || '#003da5').replace('#', '');
    if (clean.length !== 6) return [0, 61 / 255, 165 / 255];
    const r = parseInt(clean.slice(0, 2), 16) / 255;
    const g = parseInt(clean.slice(2, 4), 16) / 255;
    const b = parseInt(clean.slice(4, 6), 16) / 255;
    return [r, g, b];
  }

  function wrapLines(text, font, fontSize, maxWidth) {
    const safe = sanitizeWinAnsi(text);
    if (!safe) return [''];
    const paragraphs = safe.split('\n');
    const lines = [];
    for (const para of paragraphs) {
      const trimmed = para.trim();
      if (!trimmed) {
        lines.push('');
        continue;
      }
      const words = trimmed.split(/\s+/);
      let current = '';
      for (const word of words) {
        const candidate = current ? `${current} ${word}` : word;
        if (font.widthOfTextAtSize(candidate, fontSize) <= maxWidth) {
          current = candidate;
        } else {
          if (current) lines.push(current);
          // Break single extra-long tokens (like IBAN/hash/URL)
          if (font.widthOfTextAtSize(word, fontSize) > maxWidth) {
            let chunk = '';
            for (const ch of word) {
              if (font.widthOfTextAtSize(chunk + ch, fontSize) <= maxWidth) {
                chunk += ch;
              } else {
                if (chunk) lines.push(chunk);
                chunk = ch;
              }
            }
            current = chunk;
          } else {
            current = word;
          }
        }
      }
      if (current) lines.push(current);
    }
    return lines;
  }

  function dataUrlToUint8Array(dataUrl) {
    const match = String(dataUrl || '').match(/^data:image\/png;base64,(.+)$/i);
    if (!match) return null;
    const b64 = match[1];
    if (typeof atob === 'function') {
      const bin = atob(b64);
      const arr = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
      return arr;
    }
    if (typeof Buffer !== 'undefined') {
      return new Uint8Array(Buffer.from(b64, 'base64'));
    }
    return null;
  }

  async function generateSignedAgreementPdf(userData, signatureRecord, options) {
    const PDFLib = await loadPdfLib();
    const { PDFDocument, StandardFonts, rgb } = PDFLib;

    const opts = options || {};
    const sigRec = signatureRecord || (userData && userData.agreementSignature) || null;
    const model = buildAgreementModel(userData, opts.agentData || null, sigRec, opts);
    const { cfg, fields, clauses, docRefCode } = model;

    const sha256 = (sigRec && sigRec.sha256)
      ? sigRec.sha256
      : await computeAgreementHash(model.canonicalText);

    const pdfDoc = await PDFDocument.create();
    pdfDoc.setTitle(sanitizeWinAnsi(`${cfg.docTitleEn} — RE/MAX Inmomas (${docRefCode})`));
    pdfDoc.setAuthor('Megagestion Servicios Inmobiliarios S.L. (RE/MAX Inmomas)');
    pdfDoc.setSubject('Electronic Collaboration & Referral Agreement');

    // Cyrillic / non-WinAnsi Unicode PDF path (RU, BG, or Cyrillic partner names)
    const hasNonWinAnsi = /[^\u0000-\u00FF\u2010-\u2027\u20AC\u2190-\u21FF\u2600-\u27BF]/.test(
      `${cfg.docTitleEn} ${fields.legalEntity} ${fields.signerName} ${(clauses[0] && clauses[0].en) || ''}`
    );
    if (hasNonWinAnsi && typeof document !== 'undefined') {
      const PAGE_W = 595.28, PAGE_H = 841.89, SCALE = 2;
      const CW = Math.round(PAGE_W * SCALE), CH = Math.round(PAGE_H * SCALE);
      const MX = 42 * SCALE, MT = 46 * SCALE, MB = 52 * SCALE, W = CW - MX * 2;
      const canvases = [];
      let c, ctx, cy;
      const startPage = () => {
        c = document.createElement('canvas');
        c.width = CW; c.height = CH;
        ctx = c.getContext('2d');
        ctx.fillStyle = '#ffffff';
        ctx.fillRect(0, 0, CW, CH);
        canvases.push(c);
        cy = MT;
      };
      const ensure = (h) => { if (cy + h > CH - MB) startPage(); };
      const wrapLines = (txt, maxW, fontStr) => {
        ctx.font = fontStr;
        const words = decodeHtmlAndStrip(txt).replace(/\s+/g, ' ').trim().split(' ');
        const lines = [];
        let cur = '';
        for (const w of words) {
          const test = cur ? cur + ' ' + w : w;
          if (ctx.measureText(test).width > maxW && cur) { lines.push(cur); cur = w; }
          else cur = test;
        }
        if (cur) lines.push(cur);
        return lines;
      };
      const drawPara = (txt, sizePt, style, color, indent = 0, lhMul = 1.38) => {
        const px = sizePt * SCALE;
        const fontStr = `${style} ${px}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
        const lines = wrapLines(txt, W - indent, fontStr);
        const lh = px * lhMul;
        ctx.font = fontStr;
        ctx.fillStyle = color;
        for (const ln of lines) {
          ensure(lh + 4);
          ctx.fillText(ln, MX + indent, cy + px);
          cy += lh;
        }
      };

      startPage();
      // Header bar
      ctx.fillStyle = '#e11b22'; ctx.fillRect(MX, cy, W, 4 * SCALE); cy += 16 * SCALE;
      ctx.font = `700 ${12 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
      ctx.fillStyle = '#003da5'; ctx.textAlign = 'center';
      ctx.fillText('RE/MAX INMOMÁS  |  THE SPAIN CONNECTION', CW / 2, cy); cy += 14 * SCALE;
      ctx.font = `400 ${8 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
      ctx.fillStyle = '#64748b';
      ctx.fillText('INTERNATIONAL REFERRAL DIVISION  /  DIVISIÓN INTERNACIONAL DE REFERIDOS', CW / 2, cy); cy += 8 * SCALE;
      ctx.fillStyle = cfg.headerColor; ctx.fillRect(MX, cy, W, 1.5 * SCALE); cy += 18 * SCALE;

      // Titles
      ctx.font = `700 ${12.5 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
      ctx.fillStyle = cfg.headerColor;
      ctx.fillText(decodeHtmlAndStrip(cfg.docTitleEn), CW / 2, cy); cy += 16 * SCALE;
      ctx.font = `600 ${10 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
      ctx.fillStyle = '#e11b22';
      ctx.fillText(decodeHtmlAndStrip(cfg.docTitleEs), CW / 2, cy); cy += 16 * SCALE;
      ctx.textAlign = 'left';

      // Ref & date
      drawPara(`Ref: ${docRefCode}   |   Date: ${fields.today}`, 8.5, '400', '#64748b');
      cy += 6 * SCALE;

      // Party A & Bank summary box
      const drawKvTable = (heading, rows) => {
        ensure(36 * SCALE);
        ctx.fillStyle = cfg.headerColor;
        ctx.fillRect(MX, cy, W, 18 * SCALE);
        ctx.font = `700 ${8.8 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
        ctx.fillStyle = '#ffffff';
        ctx.fillText(decodeHtmlAndStrip(heading), MX + 8 * SCALE, cy + 12.5 * SCALE);
        cy += 18 * SCALE;
        rows.forEach(([k, v]) => {
          ensure(16 * SCALE);
          ctx.strokeStyle = '#cbd5e1'; ctx.lineWidth = 1;
          ctx.strokeRect(MX, cy, W, 16 * SCALE);
          ctx.fillStyle = '#f8fafc'; ctx.fillRect(MX + 1, cy + 1, W * 0.36, 14 * SCALE);
          ctx.font = `700 ${8 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
          ctx.fillStyle = '#334155';
          ctx.fillText(decodeHtmlAndStrip(k).slice(0, 42), MX + 6 * SCALE, cy + 11 * SCALE);
          ctx.font = `400 ${8.2 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
          ctx.fillStyle = '#0f172a';
          ctx.fillText(decodeHtmlAndStrip(v).slice(0, 68), MX + W * 0.38, cy + 11 * SCALE);
          cy += 16 * SCALE;
        });
        cy += 10 * SCALE;
      };

      drawKvTable(cfg.partyATitle, [
        [cfg.legalNameLabel, fields.legalEntity],
        [cfg.taxIdLabel, fields.taxId],
        [cfg.signerLabel, fields.signerName],
        [cfg.licenseLabel, fields.licenseNum],
        ['Address / Dirección', `${fields.fiscalAddr} (${fields.country})`],
        ['Email / Phone', `${fields.email} · ${fields.phone}`],
        [cfg.extraRowLabel, fields.extraRowValue]
      ]);
      drawKvTable(cfg.bankBoxTitle, [
        ['Account Holder / Titular', fields.bankHolder],
        ['Bank / Banco', fields.bankName],
        ['IBAN / Account', fields.bankAccount],
        ['SWIFT / BIC', fields.bankSwift]
      ]);
      drawKvTable('Party B — RE/MAX Inmomás (Spain)', [
        ['Legal Entity', 'Megagestión Servicios Inmobiliarios S.L. (CIF B-54829767)'],
        ['Representative', 'José Martínez Sánchez · Managing Broker'],
        ['Address', 'Carrer Conrado del Campo 16, 03204 Elche (Alicante), Spain']
      ]);

      // Clauses
      clauses.forEach(cl => {
        ensure(42 * SCALE);
        drawPara(cl.title, 9.5, '700', cfg.headerColor, 0, 1.3);
        ctx.fillStyle = cfg.headerColor; ctx.fillRect(MX, cy - 2, W, 1 * SCALE); cy += 4 * SCALE;
        drawPara(cl.en, 8.6, '400', '#1e293b', 0, 1.38);
        if (cl.examplePlain) {
          cy += 2 * SCALE;
          drawPara(cl.examplePlain, 8.2, '600', '#334155', 10 * SCALE, 1.35);
        }
        cy += 2 * SCALE;
        drawPara(cl.es, 8.1, 'italic 400', '#64748b', 0, 1.35);
        cy += 8 * SCALE;
      });

      // Signature & Audit Footer Block
      ensure(130 * SCALE);
      cy += 8 * SCALE;
      ctx.fillStyle = '#f4f8ff'; ctx.fillRect(MX, cy, W, 96 * SCALE);
      ctx.strokeStyle = '#003da5'; ctx.lineWidth = 1.5; ctx.strokeRect(MX, cy, W, 96 * SCALE);
      const boxY = cy;
      ctx.font = `700 ${9 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
      ctx.fillStyle = '#003da5';
      ctx.fillText('ELECTRONIC EXECUTION & AUDIT CERTIFICATE / FIRMA ELECTRÓNICA', MX + 10 * SCALE, boxY + 16 * SCALE);
      ctx.font = `400 ${8 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
      ctx.fillStyle = '#1e293b';
      ctx.fillText(`Party A: ${fields.signerName} (${fields.legalEntity})`, MX + 10 * SCALE, boxY + 32 * SCALE);
      ctx.fillText(`Signed UTC: ${fields.partyASignedDateText}   |   Status: ${fields.isActivated ? 'VALIDATED & ACTIVE' : 'BINDING OFFER'}`, MX + 10 * SCALE, boxY + 46 * SCALE);
      ctx.fillText(`Party B: Megagestión Servicios Inmobiliarios S.L. (CIF B-54829767) — Official Corporate Electronic Seal`, MX + 10 * SCALE, boxY + 60 * SCALE);
      ctx.font = `600 ${7.5 * SCALE}px monospace`;
      ctx.fillStyle = '#475569';
      ctx.fillText(`SHA-256: ${sha256}`, MX + 10 * SCALE, boxY + 76 * SCALE);
      ctx.fillText(`Ref: ${docRefCode}`, MX + 10 * SCALE, boxY + 88 * SCALE);

      if (sigRec && sigRec.signatureDataUrl) {
        try {
          const img = await new Promise((res, rej) => {
            const im = new Image(); im.onload = () => res(im); im.onerror = rej; im.src = sigRec.signatureDataUrl;
          });
          ctx.drawImage(img, MX + W - 150 * SCALE, boxY + 18 * SCALE, 138 * SCALE, 48 * SCALE);
        } catch (_) {}
      }

      // Page footers & embed PNGs
      for (let i = 0; i < canvases.length; i++) {
        const pc = canvases[i];
        const pctx = pc.getContext('2d');
        pctx.font = `400 ${7.5 * SCALE}px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif`;
        pctx.fillStyle = '#94a3b8';
        pctx.fillText(`RE/MAX Inmomás · The Spain Connection · ${docRefCode}`, MX, CH - 22 * SCALE);
        pctx.textAlign = 'right';
        pctx.fillText(`Page ${i + 1} / ${canvases.length}`, CW - MX, CH - 22 * SCALE);
        const pngData = pc.toDataURL('image/png');
        const pngBytes = dataUrlToUint8Array(pngData);
        const embedded = await pdfDoc.embedPng(pngBytes);
        const p = pdfDoc.addPage([PAGE_W, PAGE_H]);
        p.drawImage(embedded, { x: 0, y: 0, width: PAGE_W, height: PAGE_H });
      }
      const pdfBytes = await pdfDoc.save();
      const blob = typeof Blob !== 'undefined' ? new Blob([pdfBytes], { type: 'application/pdf' }) : null;
      const slugSource = sanitizeWinAnsi(fields.legalEntity !== '___________________' ? fields.legalEntity : (fields.signerName || 'Partner')).replace(/[^A-Za-z0-9]+/g, '_').replace(/^_+|_+$/g, '').slice(0, 36) || 'Partner';
      const fileName = `${cfg.filePrefix}_${slugSource}_${docRefCode}.pdf`;
      return { pdfBytes, blob, fileName, docRefCode, sha256, model };
    }

    const fontRegular = await pdfDoc.embedFont(StandardFonts.Helvetica);
    const fontBold = await pdfDoc.embedFont(StandardFonts.HelveticaBold);
    const fontItalic = await pdfDoc.embedFont(StandardFonts.HelveticaOblique);

    const PAGE_W = 595.28;
    const PAGE_H = 841.89;
    const MARGIN_X = 42;
    const MARGIN_TOP = 46;
    const MARGIN_BOTTOM = 48;
    const CONTENT_W = PAGE_W - MARGIN_X * 2;

    const [ar, ag, ab] = hexToRgbTuple(cfg.headerColor);
    const accentColor = rgb(ar, ag, ab);
    const navyColor = rgb(0, 61 / 255, 165 / 255);
    const redColor = rgb(225 / 255, 27 / 255, 34 / 255);
    const darkText = rgb(30 / 255, 41 / 255, 59 / 255);
    const mutedText = rgb(100 / 255, 116 / 255, 139 / 255);
    const borderGrey = rgb(203 / 255, 213 / 255, 225 / 255);
    const lightBg = rgb(248 / 255, 250 / 255, 252 / 255);
    const sealBg = rgb(244 / 255, 248 / 255, 255 / 255);
    const greenBg = rgb(236 / 255, 253 / 255, 245 / 255);
    const greenText = rgb(22 / 255, 101 / 255, 52 / 255);
    const white = rgb(1, 1, 1);

    const pages = [];
    let page = pdfDoc.addPage([PAGE_W, PAGE_H]);
    pages.push(page);
    let y = PAGE_H - MARGIN_TOP;

    const newPage = () => {
      page = pdfDoc.addPage([PAGE_W, PAGE_H]);
      pages.push(page);
      y = PAGE_H - MARGIN_TOP;
      return page;
    };

    const ensureSpace = (neededHeight) => {
      if (y - neededHeight < MARGIN_BOTTOM) {
        newPage();
      }
    };

    const drawCenteredText = (text, font, size, color, yPos) => {
      const safe = sanitizeWinAnsi(text);
      const w = font.widthOfTextAtSize(safe, size);
      page.drawText(safe, { x: Math.max(MARGIN_X, (PAGE_W - w) / 2), y: yPos, size, font, color });
    };

    // ---- Page 1 Header ----
    page.drawRectangle({ x: MARGIN_X, y: y - 4, width: CONTENT_W, height: 4, color: redColor });
    y -= 20;
    drawCenteredText('RE/MAX INMOMAS  |  THE SPAIN CONNECTION', fontBold, 12, navyColor, y);
    y -= 13;
    drawCenteredText('INTERNATIONAL REFERRAL DIVISION  /  DIVISION INTERNACIONAL DE REFERIDOS', fontRegular, 8, mutedText, y);
    y -= 8;
    page.drawRectangle({ x: MARGIN_X, y, width: CONTENT_W, height: 1.5, color: accentColor });
    y -= 20;

    // Document Titles
    const titleEnLines = wrapLines(cfg.docTitleEn, fontBold, 12.5, CONTENT_W);
    for (const line of titleEnLines) {
      drawCenteredText(line, fontBold, 12.5, accentColor, y);
      y -= 15;
    }
    const titleEsLines = wrapLines(cfg.docTitleEs, fontBold, 9.5, CONTENT_W);
    for (const line of titleEsLines) {
      drawCenteredText(line, fontBold, 9.5, redColor, y);
      y -= 13;
    }

    y -= 4;
    const refLine = sanitizeWinAnsi(`Date / Fecha: ${fields.today}   |   Ref: ${docRefCode}`);
    const refW = fontRegular.widthOfTextAtSize(refLine, 8.5);
    page.drawText(refLine, { x: PAGE_W - MARGIN_X - refW, y, size: 8.5, font: fontRegular, color: mutedText });
    y -= 6;
    page.drawRectangle({ x: MARGIN_X, y, width: CONTENT_W, height: 0.75, color: borderGrey });
    y -= 14;

    // ---- Helper to draw a Key-Value table ----
    const drawKvBox = (title, headerBgColor, rows) => {
      const rowHeightMin = 15;
      const padX = 7;
      const labelW = 148;
      const valW = CONTENT_W - labelW - padX * 2;

      const prepared = rows.map(([lbl, val]) => {
        const lLines = wrapLines(lbl, fontBold, 8, labelW - 8);
        const vLines = wrapLines(val, fontRegular, 8, valW - 4);
        const maxLines = Math.max(lLines.length, vLines.length, 1);
        return { lLines, vLines, h: Math.max(rowHeightMin, maxLines * 10 + 5) };
      });

      const totalH = 19 + prepared.reduce((acc, r) => acc + r.h, 0);
      ensureSpace(totalH + 8);

      // Header bar
      page.drawRectangle({ x: MARGIN_X, y: y - 19, width: CONTENT_W, height: 19, color: headerBgColor });
      page.drawText(sanitizeWinAnsi(title), { x: MARGIN_X + padX, y: y - 13, size: 8.5, font: fontBold, color: white });
      y -= 19;

      for (const r of prepared) {
        page.drawRectangle({ x: MARGIN_X, y: y - r.h, width: labelW, height: r.h, color: lightBg, borderColor: borderGrey, borderWidth: 0.6 });
        page.drawRectangle({ x: MARGIN_X + labelW, y: y - r.h, width: CONTENT_W - labelW, height: r.h, color: white, borderColor: borderGrey, borderWidth: 0.6 });
        r.lLines.forEach((ln, idx) => {
          page.drawText(ln, { x: MARGIN_X + padX, y: y - 10.5 - idx * 10, size: 8, font: fontBold, color: darkText });
        });
        r.vLines.forEach((ln, idx) => {
          page.drawText(ln, { x: MARGIN_X + labelW + padX, y: y - 10.5 - idx * 10, size: 8, font: fontRegular, color: darkText });
        });
        y -= r.h;
      }
      y -= 10;
    };

    drawKvBox(cfg.partyATitle, accentColor, [
      [cfg.legalNameLabel, fields.legalEntity],
      [cfg.taxIdLabel, fields.taxId],
      [cfg.signerLabel, fields.signerName],
      [cfg.licenseLabel, fields.licenseNum],
      ['Registered Address / Domicilio', fields.fiscalAddr],
      ['Country / Pais', fields.country],
      ['Email / Phone', `${fields.email}  |  ${fields.phone}`],
      [cfg.extraRowLabel, fields.extraRowValue]
    ]);

    drawKvBox('Party B — Receiving Brokerage / Agencia Receptora', navyColor, [
      ['Legal Name / Razon Social', 'Megagestion Servicios Inmobiliarios S.L. (RE/MAX Inmomas)'],
      ['CIF (Tax ID)', 'B-54829767'],
      ['Managing Broker', 'Jose Martinez Sanchez'],
      ['Registered Address / Domicilio', 'Carrer Conrado del Campo 16, 03204, Elche (Alicante), Spain'],
      ['Contact / Contacto', 'jose.martinez@remax.es  |  +34 647 86 19 68']
    ]);

    drawKvBox(cfg.bankBoxTitle, rgb(30 / 255, 58 / 255, 138 / 255), [
      ['Account Holder / Titular', fields.bankHolder],
      ['Bank Name / Banco', fields.bankName],
      ['Account # / IBAN', fields.bankAccount],
      ['SWIFT / BIC / Routing (ABA)', fields.bankSwift],
      ['Bank Address / Direccion', fields.bankAddress]
    ]);

    // ---- Clauses 1 to 9 ----
    for (const cl of clauses) {
      const titleSafe = sanitizeWinAnsi(cl.title);
      const enLines = wrapLines(cl.en, fontRegular, 8.8, CONTENT_W);
      const exLines = cl.examplePlain ? wrapLines(cl.examplePlain, fontBold, 8.3, CONTENT_W - 18) : [];
      const esLines = wrapLines(cl.es, fontItalic, 8.4, CONTENT_W);

      // Keep at least heading + first 3 lines together
      ensureSpace(32 + Math.min(enLines.length, 3) * 11.5);

      page.drawText(titleSafe, { x: MARGIN_X, y: y - 10, size: 9.8, font: fontBold, color: accentColor });
      y -= 13;
      page.drawRectangle({ x: MARGIN_X, y, width: CONTENT_W, height: 1, color: accentColor });
      y -= 11;

      for (const ln of enLines) {
        ensureSpace(13);
        if (ln) page.drawText(ln, { x: MARGIN_X, y, size: 8.8, font: fontRegular, color: darkText });
        y -= 11.5;
      }

      if (exLines.length) {
        const boxH = exLines.length * 11 + 10;
        ensureSpace(boxH + 6);
        page.drawRectangle({ x: MARGIN_X, y: y - boxH + 4, width: CONTENT_W, height: boxH, color: lightBg, borderColor: borderGrey, borderWidth: 0.5 });
        page.drawRectangle({ x: MARGIN_X, y: y - boxH + 4, width: 3, height: boxH, color: redColor });
        let exY = y - 8;
        for (const ln of exLines) {
          page.drawText(ln, { x: MARGIN_X + 10, y: exY, size: 8.3, font: fontBold, color: darkText });
          exY -= 11;
        }
        y -= boxH + 4;
      }

      y -= 2;
      for (const ln of esLines) {
        ensureSpace(12);
        if (ln) page.drawText(ln, { x: MARGIN_X, y, size: 8.4, font: fontItalic, color: mutedText });
        y -= 11;
      }
      y -= 8;
    }

    // ---- Execution & Corporate Electronic Seal Block ----
    const sigSectionH = 188;
    ensureSpace(sigSectionH);

    page.drawText(sanitizeWinAnsi('ELECTRONIC EXECUTION & CORPORATE SEAL / FIRMA ELECTRONICA Y SELLO CORPORATIVO'), {
      x: MARGIN_X, y: y - 10, size: 9.8, font: fontBold, color: accentColor
    });
    y -= 14;
    page.drawRectangle({ x: MARGIN_X, y, width: CONTENT_W, height: 1, color: accentColor });
    y -= 12;

    const colW = (CONTENT_W - 14) / 2;
    const boxH = 150;
    const boxTopY = y;
    const boxBottomY = boxTopY - boxH;

    // Left Box: Party A (Partner)
    page.drawRectangle({ x: MARGIN_X, y: boxBottomY, width: colW, height: boxH, color: white, borderColor: borderGrey, borderWidth: 1 });
    page.drawRectangle({ x: MARGIN_X, y: boxTopY - 18, width: colW, height: 18, color: lightBg, borderColor: borderGrey, borderWidth: 0.8 });
    page.drawText(sanitizeWinAnsi(cfg.sigHeaderA).slice(0, 48), { x: MARGIN_X + 8, y: boxTopY - 12.5, size: 8, font: fontBold, color: darkText });

    // Embed signature PNG or fallback typed cursive-like italic
    let pngEmbedded = false;
    if (sigRec && sigRec.signatureDataUrl) {
      const pngBytes = dataUrlToUint8Array(sigRec.signatureDataUrl);
      if (pngBytes && pngBytes.length > 0) {
        try {
          const pngImg = await pdfDoc.embedPng(pngBytes);
          const maxImgW = colW - 24;
          const maxImgH = 44;
          const dims = pngImg.scaleToFit(maxImgW, maxImgH);
          const imgX = MARGIN_X + (colW - dims.width) / 2;
          const imgY = boxTopY - 26 - dims.height;
          page.drawImage(pngImg, { x: imgX, y: imgY, width: dims.width, height: dims.height });
          pngEmbedded = true;
        } catch (_) {}
      }
    }
    if (!pngEmbedded) {
      const typedPreview = sanitizeWinAnsi(fields.signerName !== '___________________' ? fields.signerName : 'Pending Signature');
      page.drawText(typedPreview, { x: MARGIN_X + 12, y: boxTopY - 52, size: 13, font: fontItalic, color: navyColor });
    }
    page.drawRectangle({ x: MARGIN_X + 10, y: boxTopY - 74, width: colW - 20, height: 0.8, color: borderGrey });

    const leftLines = [
      `Name / Nombre: ${fields.signerName}`,
      `Role / Cargo: ${fields.signerTitle}`,
      `Signed / Firmado: ${fields.partyASignedDateText}`,
      `Method / Metodo: ${sigRec && sigRec.signatureMode === 'typed' ? 'Electronic Typed Signature' : 'Electronic Drawn Signature'}`
    ];
    leftLines.forEach((ln, idx) => {
      const wrapped = wrapLines(ln, fontRegular, 7.6, colW - 16);
      page.drawText(wrapped[0] || '', { x: MARGIN_X + 8, y: boxTopY - 88 - idx * 13, size: 7.6, font: fontRegular, color: darkText });
    });

    // Right Box: Party B Official Corporate Electronic Seal
    const rightX = MARGIN_X + colW + 14;
    page.drawRectangle({ x: rightX, y: boxBottomY, width: colW, height: boxH, color: sealBg, borderColor: navyColor, borderWidth: 1.5 });
    page.drawRectangle({ x: rightX + 3, y: boxBottomY + 3, width: colW - 6, height: boxH - 6, borderColor: rgb(147 / 255, 197 / 255, 253 / 255), borderWidth: 0.6 });
    page.drawRectangle({ x: rightX, y: boxTopY - 20, width: colW, height: 20, color: navyColor });
    page.drawText('OFFICIAL CORPORATE ELECTRONIC SEAL', { x: rightX + 14, y: boxTopY - 13.5, size: 8.2, font: fontBold, color: white });

    const sealLines = [
      { text: 'Megagestion Servicios Inmobiliarios S.L.', font: fontBold, size: 8.6, color: navyColor },
      { text: 'RE/MAX Inmomas  -  The Spain Connection', font: fontBold, size: 8.0, color: redColor },
      { text: 'CIF: B-54829767  |  Elche (Alicante), Spain', font: fontRegular, size: 7.6, color: darkText },
      { text: 'Authorized Rep.: Jose Martinez Sanchez', font: fontBold, size: 7.8, color: darkText },
      { text: 'Title: Managing Broker / Corredor', font: fontRegular, size: 7.5, color: mutedText }
    ];
    sealLines.forEach((item, idx) => {
      page.drawText(sanitizeWinAnsi(item.text), {
        x: rightX + 10, y: boxTopY - 36 - idx * 13, size: item.size, font: item.font, color: item.color
      });
    });

    const sealBadgeY = boxBottomY + 12;
    const sealBadgeH = 32;
    const badgeFill = fields.isActivated ? greenBg : rgb(219 / 255, 234 / 255, 254 / 255);
    const badgeBorder = fields.isActivated ? rgb(22 / 255, 163 / 255, 74 / 255) : navyColor;
    const badgeTxtColor = fields.isActivated ? greenText : navyColor;
    page.drawRectangle({ x: rightX + 10, y: sealBadgeY, width: colW - 20, height: sealBadgeH, color: badgeFill, borderColor: badgeBorder, borderWidth: 0.9 });
    const badgeLine1 = fields.isActivated
      ? 'VALIDATED & ACTIVE / VALIDADO Y ACTIVO'
      : 'BINDING OFFER - ACTIVE UPON VALIDATION';
    const badgeLine2 = fields.isActivated
      ? (fields.validatedDateText || fields.partyASignedDateText)
      : 'Electronic Seal Issued by RE/MAX Inmomas';
    page.drawText(sanitizeWinAnsi(badgeLine1), { x: rightX + 16, y: sealBadgeY + 18, size: 7.4, font: fontBold, color: badgeTxtColor });
    page.drawText(sanitizeWinAnsi(badgeLine2), { x: rightX + 16, y: sealBadgeY + 7, size: 7.1, font: fontRegular, color: badgeTxtColor });

    // ---- Final Page: Electronic Signature Audit Certificate ----
    newPage();
    page.drawRectangle({ x: MARGIN_X, y: y - 4, width: CONTENT_W, height: 4, color: navyColor });
    y -= 20;
    drawCenteredText('ELECTRONIC SIGNATURE AUDIT CERTIFICATE', fontBold, 13, navyColor, y);
    y -= 13;
    drawCenteredText('CERTIFICADO DE EVIDENCIA ELECTRONICA Y TRAZABILIDAD', fontBold, 9.5, redColor, y);
    y -= 10;
    page.drawRectangle({ x: MARGIN_X, y, width: CONTENT_W, height: 1, color: borderGrey });
    y -= 16;

    const statusLabel = fields.isActivated
      ? 'VALIDATED & ACTIVE (Partner Signed + Admin Validated)'
      : fields.isPartnerSigned
        ? 'SIGNED BY PARTNER (Pending Admin Portal Validation)'
        : 'DRAFT / PRE-SIGNATURE PREVIEW';

    const geoStr = [sigRec && sigRec.geoCity, sigRec && sigRec.geoCountry].filter(Boolean).join(', ') || 'Not reported by proxy';
    const validatorText = (sigRec && (sigRec.validatedByName || sigRec.validatedByEmail))
      ? `${sigRec.validatedByName || 'Admin'} (${sigRec.validatedByEmail || ''})`
      : (fields.isActivated ? 'RE/MAX Inmomas Administration' : 'Pending Portal Validation');

    drawKvBox('1. Document & Integrity Fingerprint / Huella de Integridad del Documento', navyColor, [
      ['Certificate / Ref ID', docRefCode],
      ['Contract Version', (sigRec && sigRec.version) || '2.0-electronic'],
      ['Document Type', `${cfg.docTitleEn} (${cfg.role})`],
      ['Current Status', statusLabel],
      ['SHA-256 Document Hash', sha256]
    ]);

    drawKvBox('2. Signatory Identity & Audit Trail / Identidad del Firmante y Trazabilidad', accentColor, [
      ['Legal Entity / Razon Social', fields.legalEntity],
      ['Tax ID / NIF / EIN', fields.taxId],
      ['Signer Full Name', fields.signerName],
      ['Signer Role / Cargo', fields.signerTitle],
      ['Authenticated Email', (sigRec && sigRec.signerEmail) || fields.email],
      ['Portal User ID', (userData && userData.id) || '—'],
      ['Signature Timestamp (UTC)', (sigRec && sigRec.signedAtUtc) ? formatUtcAndMadrid(sigRec.signedAtUtc) : 'Pending signature'],
      ['Client IP Address', (sigRec && sigRec.ip) || '—'],
      ['Geo Location (Header)', geoStr],
      ['Browser / User-Agent', (sigRec && sigRec.userAgent) || '—'],
      ['Express Consent', (sigRec && sigRec.consentAccepted) ? 'ACCEPTED: Electronic execution under eIDAS, LSSI-CE & ESIGN Act' : 'Pending']
    ]);

    drawKvBox('3. Party B Corporate Seal & Activation / Sello Corporativo y Activacion', rgb(22 / 255, 101 / 255, 52 / 255), [
      ['Issuing Entity', 'Megagestion Servicios Inmobiliarios S.L. (RE/MAX Inmomas)'],
      ['CIF / Address', 'B-54829767 | Carrer Conrado del Campo 16, 03204, Elche (Alicante), Spain'],
      ['Corporate Representative', 'Jose Martinez Sanchez (Managing Broker)'],
      ['Activation Timestamp (UTC)', fields.isActivated ? (fields.validatedDateText || formatUtcAndMadrid(new Date().toISOString())) : 'Pending Portal Validation'],
      ['Validated By', validatorText]
    ]);

    const legalNote = 'LEGAL VALIDITY NOTICE: This Electronic Signature Audit Certificate forms an integral part of the executed Agreement (' + docRefCode + '). The cryptographic SHA-256 hash guarantees the integrity of the document terms and party details recorded at the time of signature. Valid under EU Regulation 910/2014 (eIDAS), Spanish Law 34/2002 (LSSI-CE), Spanish Civil Code, US ESIGN Act / UETA, and Canadian Electronic Commerce legislation.';
    const legalLines = wrapLines(legalNote, fontRegular, 7.8, CONTENT_W - 16);
    const legalBoxH = legalLines.length * 10.5 + 14;
    ensureSpace(legalBoxH + 10);
    page.drawRectangle({ x: MARGIN_X, y: y - legalBoxH, width: CONTENT_W, height: legalBoxH, color: lightBg, borderColor: borderGrey, borderWidth: 0.8 });
    let ly = y - 12;
    for (const ln of legalLines) {
      page.drawText(ln, { x: MARGIN_X + 8, y: ly, size: 7.8, font: fontRegular, color: mutedText });
      ly -= 10.5;
    }

    // ---- Footer page numbers on all pages ----
    const totalPages = pages.length;
    pages.forEach((p, idx) => {
      const footerTxt = sanitizeWinAnsi(`RE/MAX Inmomas - The Spain Connection  |  Ref: ${docRefCode}  |  Page ${idx + 1} of ${totalPages}`);
      p.drawText(footerTxt, { x: MARGIN_X, y: 24, size: 7.5, font: fontRegular, color: mutedText });
    });

    const pdfBytes = await pdfDoc.save();
    const blob = typeof Blob !== 'undefined' ? new Blob([pdfBytes], { type: 'application/pdf' }) : null;
    const slugSource = (fields.legalEntity !== '___________________' ? fields.legalEntity : fields.signerName)
      .replace(/[^a-zA-Z0-9À-ÿ]+/g, '_')
      .replace(/^_+|_+$/g, '') || 'Partner';
    const fileName = `${cfg.filePrefix}_${slugSource}_${docRefCode}.pdf`;

    return { pdfBytes, blob, fileName, docRefCode, sha256, model };
  }

  async function downloadSignedAgreementPdf(userData, agentData, options) {
    try {
      const opts = options || {};
      const sessionUser = (App.auth && typeof App.auth.getCurrentUser === 'function') ? App.auth.getCurrentUser() : null;
      const user = userData || sessionUser || {};
      const res = await generateSignedAgreementPdf(user, user.agreementSignature || null, { agentData: agentData || null, lang: opts.lang || null });
      if (!res || !res.blob || typeof document === 'undefined') return res;

      const url = URL.createObjectURL(res.blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = res.fileName;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(url), 5000);

      if (App.utils && typeof App.utils.showToast === 'function') {
        App.utils.showToast('📥 PDF oficial con Sello Electrónico y Certificado descargado.', 'success');
      }
      return res;
    } catch (err) {
      console.error('[AgreementPDF] Error generating PDF:', err);
      if (App.utils && typeof App.utils.showToast === 'function') {
        App.utils.showToast('Error al generar el PDF certificado: ' + (err.message || err), 'error');
      }
      throw err;
    }
  }

  function buildAgreementLangSelectHtml(selectId, selectedLang) {
    const active = resolveAgreementLang(selectedLang);
    return `<select id="${selectId}" class="form-control" style="width:auto; min-width:210px; padding:5px 10px; font-size:0.84rem; font-weight:600; border-radius:6px; border:1px solid #cbd5e1; background:#fff; color:#1e293b;" onchange="App.switchAgreementPreviewLang && App.switchAgreementPreviewLang(this.value)">
      ${AGREEMENT_LANG_OPTIONS.map(o => `<option value="${o.code}"${o.code === active ? ' selected' : ''}>${o.label}</option>`).join('')}
    </select>`;
  }

  App.switchAgreementPreviewLang = function(newLang) {
    const state = App._lastAgreementPreview;
    if (!state) return;
    const model = buildAgreementModel(state.userData, state.agentData, null, { lang: newLang });
    state.lang = model.activeLang;
    const frame = document.getElementById('agreement-preview-frame');
    if (frame) frame.srcdoc = model.html;
    const modalTitle = document.querySelector('.modal__title');
    if (modalTitle) {
      const titleText = model.activeLang === 'es' ? model.cfg.docTitleEs : model.cfg.docTitleEn;
      modalTitle.textContent = `👁️ ${titleText}`;
    }
  };

  /**
   * generateReferralAgreementDoc(userData, agentData, options)
   * Generates Word (.doc) or preview modal (backwards compatible).
   */
  App.generateReferralAgreementDoc = function(userData, agentData, options) {
    const opts = options || {};
    const model = buildAgreementModel(userData, agentData, null, opts);
    const { cfg, fields, docRefCode, html, activeLang } = model;
    const isTemplate = fields.isTemplate;

    const slugSource = isTemplate
      ? 'Plantilla'
      : (((model.targetRole === 'realtor_broker' || model.targetRole === 'realtor_direct') && fields.agentName)
          ? fields.agentName
          : (fields.legalEntity !== '___________________' ? fields.legalEntity : fields.signerName || 'Partner'))
          .replace(/[^a-zA-Z0-9À-ÿ]+/g, '_')
          .replace(/^_+|_+$/g, '');

    const fileName = `${cfg.filePrefix}_${slugSource}_${new Date().toISOString().slice(0, 10)}.doc`;

    if (opts.preview) {
      App._lastAgreementPreview = { userData, agentData, lang: activeLang };
      const iframeId = 'agreement-preview-frame';
      const modalTitleText = activeLang === 'es' ? cfg.docTitleEs : cfg.docTitleEn;
      if (App.utils && typeof App.utils.showModal === 'function') {
        App.utils.showModal({
          title: `👁️ ${escHtml(modalTitleText)}`,
          className: 'modal--wide',
          body: `
            <div style="display:flex; align-items:center; justify-content:space-between; gap:0.75rem; flex-wrap:wrap; margin-bottom:0.65rem; padding:0.55rem 0.75rem; background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px;">
              <label for="agreement-preview-lang-select" style="font-size:0.84rem; font-weight:700; color:#1e3a8a; margin:0;">
                🌐 Idioma del Acuerdo / Agreement Language:
              </label>
              ${buildAgreementLangSelectHtml('agreement-preview-lang-select', activeLang)}
            </div>
            <iframe id="${iframeId}" title="Vista previa del acuerdo" style="width:100%; height:68vh; border:1px solid #e5e7eb; border-radius:8px; background:#fff;"></iframe>
          `,
          footer: `
            <button type="button" class="btn btn-outline btn-sm" onclick="App.utils.closeModal()">Cerrar / Close</button>
            <button type="button" class="btn btn-outline btn-sm" style="margin-left:0.5rem;" onclick="App.generateReferralAgreementDoc(App._lastAgreementPreview.userData, App._lastAgreementPreview.agentData, { lang: App._lastAgreementPreview.lang })">⬇️ Word (.doc)</button>
            <button type="button" class="btn btn-primary btn-sm" style="margin-left:0.5rem;" onclick="App.downloadSignedAgreementPdf(App._lastAgreementPreview.userData, App._lastAgreementPreview.agentData, { lang: App._lastAgreementPreview.lang })">📄 PDF Oficial</button>
          `
        });
        const frame = document.getElementById(iframeId);
        if (frame) frame.srcdoc = html;
      } else {
        const w = window.open('', '_blank');
        if (w) { w.document.open(); w.document.write(html); w.document.close(); }
      }
      return;
    }

    const blob = new Blob(['\ufeff', html], { type: 'application/msword' });
    const url  = URL.createObjectURL(blob);
    const a    = document.createElement('a');
    a.href     = url;
    a.download = fileName;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(() => URL.revokeObjectURL(url), 5000);

    if (App.utils && typeof App.utils.showToast === 'function') {
      App.utils.showToast(`📄 ${cfg.toastLabel}`, 'success');
    }
    return { docRefCode, fileName };
  };

  App.AGREEMENT_LANG_OPTIONS = AGREEMENT_LANG_OPTIONS;
  App.buildAgreementModel = buildAgreementModel;
  App.computeAgreementHash = computeAgreementHash;
  App.generateSignedAgreementPdf = generateSignedAgreementPdf;
  App.downloadSignedAgreementPdf = downloadSignedAgreementPdf;

})();
