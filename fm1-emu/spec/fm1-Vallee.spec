# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Vallee.webp

Name: fm1-Vallee
Version: 1.1
Release: 1%{?dist}
Summary: An esoteric moodbox. Write your own songs, or let the alchemist conjure one whole. Cast THE SPELL to perform it live, each key a part of the song. Pour the mix through the ALEMBIC, a retro color engine. Thirteen synth engines and sampled drum kits, all in one package.
License: GPL-3.0
URL: https://github.com/tammygucci/valee
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/valle-1.1.fwsc

%description
An esoteric moodbox. Write your own songs, or let the alchemist conjure one whole. Cast THE SPELL to perform it live, each key a part of the song. Pour the mix through the ALEMBIC, a retro color engine. Thirteen synth engines and sampled drum kits, all in one package.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1