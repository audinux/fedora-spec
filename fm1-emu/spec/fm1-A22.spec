# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-A22.webp

Name: fm1-A22
Version: 1.0.1
Release: 1%{?dist}
Summary: An FM workstation: fifteen engines (FM, electric piano, analog, wavetable, drums, 8-bit chip, modelled saxophone, clarinet and flute, and more) with eight algorithms each, eight effects, a four-track tape with knob automation, a mixer, sequencers and colour vector graphics. Derived from h1 by Jake…
License: MIT
URL: https://github.com/abektes/a22
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/a22-1.0.1.fwsc

%description
An FM workstation: fifteen engines (FM, electric piano, analog, wavetable, drums, 8-bit chip, modelled saxophone, clarinet and flute, and more) with eight algorithms each, eight effects, a four-track tape with knob automation, a mixer, sequencers and colour vector graphics. Derived from h1 by Jake…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1